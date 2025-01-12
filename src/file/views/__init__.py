from .clinic_data import ClinicDataViewSet
from .diagnos import DiagnosisViewSet
from .sample import SampleViewSet
from .file import FileViewSet, FileReportView, FileReceptionView, FileDiagnosisView



__all__ = [
    'ClinicDataViewSet',
    'DiagnosisViewSet',
    'SampleViewSet',
    'FileViewSet',
    'FileReportView',
    'FileReceptionView',
    'FileDiagnosisView',
]