from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    StatusDistributionView,
    SampleTypeAnalysisView,
    FilesCreatedOverTimeView,
    TumorDistributionView,
    SpeechRecognitionView,
    PathologyVQAView,
    # ActivityLogViewSet,
)

router = DefaultRouter()
# router.register("activity-logs", ActivityLogViewSet, basename="activity-log")

urlpatterns = [
    path("", include(router.urls)),
    path("status-distribution/", StatusDistributionView.as_view(), name="status-distribution"),
    path("sample-type-analysis/", SampleTypeAnalysisView.as_view(), name="sample-type-analysis"),
    path("files-created-over-time/", FilesCreatedOverTimeView.as_view(), name="files-created-over-time"),
    path("tumor-distribution/", TumorDistributionView.as_view(), name="tumor-distribution"),
    path("speech-recognition/", SpeechRecognitionView.as_view(), name="speech-recognition"),
    path("pathology-vqa/", PathologyVQAView.as_view(), name="pathology-vqa"),
]