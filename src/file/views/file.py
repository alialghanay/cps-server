from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from rest_framework.decorators import action
from common.adapter import camel_to_snake

from file.models import File
from file.serializers import FileSerializer

class FileViewSet(viewsets.ModelViewSet):
    """
    A unified ViewSet for all File operations.

    Core logic:
      - Everyone must be authenticated.
      - "reception" can create new files, but once a file has a diagnosis, 
        they can't update it.
      - "data_entry", "specialist", "consultant", "admin" can do normal 
        create+update even if there's a diagnosis.
      - We allow searching on `file_no`, `patient__username`, etc. via ?search=.
    """

    queryset = File.objects.all().order_by("created_at")
    serializer_class = FileSerializer

    # Roles that can create
    ALLOWED_CREATE_ROLES = ["Reception", "DataEntry", "Specialist", "Consultant", "Admin"]
    # Roles that can update (excludes "reception" if the file has a diagnosis)
    ALLOWED_UPDATE_ROLES = ["DataEntry", "Specialist", "Consultant", "Admin", "SHO"]

    def get_permissions(self):
        """
        Basic requirement: user must be authenticated.
        """
        return [IsAuthenticated()]

    def get_serializer_context(self):
        """
        Pass request into the serializer's context for nested creation logic.
        """
        return {"request": self.request}

    def get_queryset(self):
        """
        Filters the queryset based on the user's role.
        """
        qs = super().get_queryset()
        user_role = getattr(self.request, "user_role", None)
        user = self.request.user
        # Filter based on user role
        if user_role == "Reception":
            # Reception can only see files with status 'pending'
            qs = qs.filter(status="pending")
        elif user_role == "DataEntry":
            # Data Entry can only see files assigned to them
            qs = qs.filter(assigned_data_entry=user)
        elif user_role == "SHO":
            # SHO can only see files assigned to them
            qs = qs.filter(assigned_sho=user)
        elif user_role in ["Admin", "Consultant", "Specialist"]:
            # Admin, Consultant, and Specialist can see all files
            pass
        else:
            # For unrecognized roles, return an empty queryset
            qs = qs.none()

        # Optional search filtering
        search = self.request.query_params.get("search")
        if search:
            qs = qs.filter(
                Q(file_no__icontains=search) |
                Q(patient__username__icontains=search) |
                Q(patient__full_name_in_arabic__icontains=search)
            )

        return qs

    #
    # ========== CREATE logic ==========
    #
    def perform_create(self, serializer):
        """
        Enforce role checks on CREATE. 
        e.g., "reception" can create a brand-new file, 
        also "data_entry", "specialist", "consultant", "admin" can do so.
        """
        user_role = getattr(self.request, "user_role", None)
        if user_role not in self.ALLOWED_CREATE_ROLES:
            raise PermissionDenied(f"Role '{user_role}' is not allowed to create a file.")
        serializer.save()

    #
    # ========== UPDATE / PATCH logic ==========
    #
    def perform_update(self, serializer):
        """
        Enforce role checks on UPDATE. 
        - If user is "reception", they can only update if there's NO diagnosis yet. 
        - If user is in ALLOWED_UPDATE_ROLES, they can update freely.
        """
        user_role = getattr(self.request, "user_role", None)
        instance = self.get_object()

        if user_role == "Reception":
            # If there's a diagnosis, block
            if instance.diagnosis:
                raise PermissionDenied("Cannot update a File that already has a Diagnosis.")
        else:
            # If user is not in ALLOWED_UPDATE_ROLES, deny
            if user_role not in self.ALLOWED_UPDATE_ROLES:
                raise PermissionDenied(f"Role '{user_role}' is not allowed to update a file.")

        serializer.save()

    #
    # ========== DESTROY logic (optional) ==========
    #
    def perform_destroy(self, instance):
        """
        Only allow 'admin' to delete files, for example.
        """
        user_role = getattr(self.request, "user_role", None)
        if user_role != "Admin":
            raise PermissionDenied("Only admin can delete files.")
        instance.delete()
    
    @action(detail=True, methods=["patch"], url_path="assign")
    def assign_sho_data_entry(self, request, pk=None):
        """
        Custom endpoint to assign a SHO and Data Entry to a file and update the status to 'assigned'.
        """
        file_obj = self.get_object()

        # Use `request.user_role` set by the middleware
        user_role = getattr(request, "user_role", None)
        if user_role not in ["Specialist", "Consultant", "Admin"]:
            return Response({"detail": "Permission denied."}, status=403)

        # Convert incoming camelCase keys to snake_case
        data = {camel_to_snake(k): v for k, v in request.data.items()}
        sho_id = data.get("sho_id")
        data_entry_id = data.get("data_entry_id")
        

        if not sho_id and not data_entry_id:
            return Response({"detail": "Both sho_id and data_entry_id are missing."}, status=400)

        # Assign the SHO
        if sho_id:
            try:
                from user.models import Doctor
                sho = Doctor.objects.get(pk=sho_id)
                file_obj.assigned_sho = sho
            except Doctor.DoesNotExist:
                return Response({"detail": "SHO user not found."}, status=404)

        # Assign the Data Entry
        if data_entry_id:
            try:
                from user.models import Employee
                data_entry = Employee.objects.get(pk=data_entry_id)
                file_obj.assigned_data_entry = data_entry
            except Employee.DoesNotExist:
                return Response({"detail": "Data Entry user not found."}, status=404)

        
        file_obj.save()

        # Use the serializer to return the updated object
        serializer = self.get_serializer(file_obj)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=["patch"], url_path="approve-diagnosis")
    def approve_diagnosis(self, request, pk=None):
        """
        A custom endpoint to explicitly 'approve/unapprove' the Diagnosis associated with this File
        based on the `isApproved` parameter in the request.
        The approving user is saved as the referring doctor.
        """
        file_obj = self.get_object()

        # Check that a Diagnosis actually exists
        if not file_obj.diagnosis:
            return Response({"detail": "No diagnosis found on this file."}, status=status.HTTP_400_BAD_REQUEST)

        # Role check (make sure they can approve/unapprove)
        user_role = getattr(request, "user_role", None)
        allowed_roles = ["Specialist", "Consultant", "Admin"]
        if user_role not in allowed_roles:
            raise PermissionDenied("You do not have permission to approve/unapprove this diagnosis.")

        # Extract the `isApproved` parameter from the request
        is_approve = request.data.get("isApproved")
        if is_approve is None:
            return Response({"detail": "The 'isApproved' parameter is required."}, status=status.HTTP_400_BAD_REQUEST)

        # Validate that `isApproved` is a boolean
        if not isinstance(is_approve, bool):
            return Response({"detail": "'isApproved' must be a boolean value."}, status=status.HTTP_400_BAD_REQUEST)

        # Set the approval state based on `isApproved`
        file_obj.diagnosis.is_approved = is_approve
        action = "approved" if is_approve else "unapproved"

        # Update the referring doctor if approved
        if is_approve:
            if hasattr(request.user, "doctor"):  # Ensure the user is a Doctor
                file_obj.referring_doctors = request.user.doctor
            else:
                return Response({"detail": "Only doctors can approve this file."}, status=status.HTTP_400_BAD_REQUEST)

        # Save the updated diagnosis
        file_obj.diagnosis.save()

        # Optionally update the file status
        if is_approve:
            file_obj.status = "ready_download"
        else:
            file_obj.status = "in_progress"  # Or any other status for unapproved
            file_obj.referring_doctors = None  # Clear referring doctor if unapproved

        file_obj.save()

        return Response(
            {"detail": f"Diagnosis successfully {action}."},
            status=status.HTTP_200_OK
        )