from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import (
    FileViewSet,
    DiagnosisViewSet,
    SampleViewSet
)

router = DefaultRouter()

# Our main "File" endpoint
router.register(r'files', FileViewSet, basename='files')

# Our "Diagnosis" endpoint, if you still want direct CRUD or approval
router.register(r'diagnoses', DiagnosisViewSet, basename='diagnosis')

# Our minimal "Sample" endpoint for retrieving/updating sample images, etc.
router.register(r'samples', SampleViewSet, basename='sample')


urlpatterns = [
    path('api/', include(router.urls)),
]