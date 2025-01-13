from rest_framework import viewsets, permissions
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.exceptions import PermissionDenied
from file.models import File
from file.serializers import FileSerializer
from rest_framework.permissions import IsAuthenticated
from user.permissions import IsPatient, IsEmployeeRole, IsDoctor
from rest_framework.filters import SearchFilter
from django.contrib.postgres.search import TrigramSimilarity
from django.db.models import Q

class FileViewSet(viewsets.ModelViewSet):
    queryset = File.objects.all()
    serializer_class = FileSerializer
    allowed_roles = ['data_entry', 'specialist', 'consultant']

    def get_serializer_context(self):
        """Pass request context to the serializer."""
        return {'request': self.request}

class FileReceptionView(viewsets.ModelViewSet):
    """
    View to list all files but cannot update files with a Diagnosis relation.
    Reception users will only have read access.
    """
    queryset = File.objects.all()
    serializer_class = FileSerializer
    # Only Employee, Doctor users can access this view
    allowed_roles = ['data_entry', 'reception', 'specialist', 'consultant']

    def get_serializer_context(self):
        """Pass request context to the serializer."""
        print ("in view request", self.request)
        return {'request': self.request}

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
