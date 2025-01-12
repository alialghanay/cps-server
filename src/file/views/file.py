from rest_framework import viewsets, permissions
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.exceptions import PermissionDenied
from file.models import File
from file.serializers import FileSerializer
from user.models import Admin
from rest_framework.permissions import IsAuthenticated
from user.permissions import IsPatient, IsAdmin, IsDoctor, IsReception
from rest_framework.filters import SearchFilter
from django.contrib.postgres.search import TrigramSimilarity
from django.db.models import Q

class FileViewSet(viewsets.ModelViewSet):
    queryset = File.objects.all()
    serializer_class = FileSerializer
    
    def get_serializer_context(self):
        """Pass request context to the serializer."""
        return {'request': self.request}
    

class FileReportView(viewsets.ReadOnlyModelViewSet):
    """
    View to list all files that have a Diagnosis with is_approved=True.
    Accessible to all authenticated users.
    """
    queryset = File.objects.filter(diagnosis__is_approved=True)
    serializer_class = FileSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Override the queryset to only return files with a diagnosis that is approved."""
        return self.queryset


class FileReceptionView(viewsets.ReadOnlyModelViewSet):
    """
    View to list all files but cannot update files with a Diagnosis relation.
    Reception users will only have read access.
    """
    queryset = File.objects.all()
    serializer_class = FileSerializer
    # Only Admin, Doctor And Reception users can access this view
    permission_classes = [IsAuthenticated, IsAdmin | IsDoctor | IsReception]

    def get_queryset(self):
        """Filter out files that have a Diagnosis relation."""
        queryset = super().get_queryset()
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(file_no__icontains=search) |
                Q(patient__username__icontains=search) |
                Q(patient__full_name_in_arabic__icontains=search)
            )
        return queryset.exclude(diagnosis__isnull=False)

    def update(self, request, *args, **kwargs):
        """Prevent updating files with a Diagnosis relation."""
        file = self.get_object()
        if file.diagnosis:
            raise PermissionDenied("Cannot update files with a Diagnosis relation.")
        return super().update(request, *args, **kwargs)


class FileDiagnosisView(viewsets.ModelViewSet):
    """
    View to list files but only allow updating Diagnosis data.
    If Diagnosis is approved, only admins can modify the 'is_approved' field.
    """
    queryset = File.objects.all()
    serializer_class = FileSerializer
    permission_classes = [IsAuthenticated, IsAdmin | IsDoctor]

    def get_queryset(self):
        """Return all files but filter out files without Diagnosis."""
        return self.queryset.exclude(diagnosis__isnull=True)

    def update(self, request, *args, **kwargs):
        """Allow updating Diagnosis fields, with restrictions on 'is_approved'."""
        file = self.get_object()
        diagnosis_data = request.data.get("diagnosis", {})
        diagnosis = file.diagnosis

        if diagnosis and 'is_approved' in diagnosis_data:
            # If the Diagnosis is approved, only admins can change 'is_approved'
            if diagnosis.is_approved and not request.user.is_staff:
                raise PermissionDenied("Only admins can change 'is_approved' once it is approved.")
        
        # Continue with updating the file
        return super().update(request, *args, **kwargs)

    def perform_update(self, serializer):
        """Override perform_update to ensure 'updated_by' is always set."""
        request = self.context.get('request')
        file = serializer.instance
        file.updated_by = request.user
        file.save()
        return super().perform_update(serializer)