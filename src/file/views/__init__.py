from .clinic_data import ClinicDataViewSet
from .diagnos import DiagnosisViewSet
from .sample import SampleViewSet
from .file import FileViewSet, FileReceptionView



__all__ = [
    'ClinicDataViewSet',
    'DiagnosisViewSet',
    'SampleViewSet',
    'FileViewSet',
    'FileReceptionView',
]