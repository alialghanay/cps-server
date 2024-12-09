from rest_framework import viewsets
from models import File
from serializers import FileSerializer
from .clinic_data import ClinicDataViewSet
from .diagnos import DiagnosisViewSet
from .sample import SampleViewSet

class FileViewSet(viewsets.ModelViewSet):
    queryset = File.objects.all()
    serializer_class = FileSerializer

__all__ = ['FileViewSet', 'ClinicDataViewSet', 'DiagnosisViewSet', 'SampleViewSet']