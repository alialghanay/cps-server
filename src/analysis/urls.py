from django.urls import path
from .views import (
    StatusDistributionView,
    SampleTypeAnalysisView,
    FilesCreatedOverTimeView,
    TumorDistributionView,
    SpeechRecognitionView,
    PathologyVQAView
)

urlpatterns = [
    path("status-distribution/", StatusDistributionView.as_view(), name="status-distribution"),
    path("sample-type-analysis/", SampleTypeAnalysisView.as_view(), name="sample-type-analysis"),
    path("files-created-over-time/", FilesCreatedOverTimeView.as_view(), name="files-created-over-time"),
    path("tumor-distribution/", TumorDistributionView.as_view(), name="tumor-distribution"),
    path("speech-recognition/", SpeechRecognitionView.as_view(), name="speech-recognition"),
    path("pathology-vqa/", PathologyVQAView.as_view(), name="pathology-vqa"),
]