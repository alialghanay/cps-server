from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.exceptions import PermissionDenied
from rest_framework.decorators import action

from file.models import Diagnosis
from file.serializers import DiagnosisSerializer
from user.models import User

class DiagnosisViewSet(viewsets.ModelViewSet):
    """
    A ViewSet for creating, retrieving, updating, and optionally approving Diagnoses.
    """

    queryset = Diagnosis.objects.all()
    serializer_class = DiagnosisSerializer

    def get_serializer_context(self):
        """
        Pass request context (for user info, etc.) into the serializer.
        """
        return {'request': self.request}

    #
    # --- CREATE LOGIC ---
    #
    def perform_create(self, serializer):
        """
        Hook into the creation process to enforce role checks, file status checks, etc.
        """
        user = self.request.user

        # Example allowed roles to CREATE a diagnosis:
        allowed_roles = ["sho", "data_entry", "specialist", "consultant", "admin"]
        if getattr(user, "role", None) not in allowed_roles:
            raise PermissionDenied("You do not have permission to create a diagnosis.")

        # The serializer logic will also enforce "file" reference
        # and check if the file is in a valid status. 
        # (That logic is in the DiagnosisSerializer.create() method.)
        serializer.save()
        # No return needed. DRF automatically returns the created object.

    #
    # --- UPDATE LOGIC ---
    #
    def perform_update(self, serializer):
        """
        Hook into the update process to prevent editing after approval, 
        or require admin for certain changes, etc.
        """
        instance = self.get_object()
        user = self.request.user

        # If the diagnosis is already approved, perhaps only an admin can update it
        if instance.is_approved and not (user.is_admin()):
            raise PermissionDenied("This diagnosis is already approved. Only an admin can modify it.")

        serializer.save()

    #
    # --- OPTIONAL: CUSTOM ACTION TO APPROVE ---
    #
    @action(methods=['post'], detail=True, url_path='approve')
    def approve_diagnosis(self, request, pk=None):
        """
        A custom endpoint to explicitly 'approve' a diagnosis if user has the right role
        (e.g., specialist, consultant, or admin).
        """
        instance = self.get_object()
        user = request.user

        # Suppose these are the only roles allowed to approve
        allowed_approvers = ["specialist", "consultant", "admin"]
        if getattr(user, "role", None) not in allowed_approvers:
            raise PermissionDenied("You do not have permission to approve this diagnosis.")

        if instance.is_approved:
            return Response({"detail": "Diagnosis is already approved."}, status=status.HTTP_400_BAD_REQUEST)

        # Approve the diagnosis
        instance.is_approved = True
        instance.save()

        # The File's `save()` logic should pick up that the diagnosis is approved
        # and set status='ready_download' (if you have that in the File model).

        return Response(
            {"detail": "Diagnosis approved successfully."}, 
            status=status.HTTP_200_OK
        )