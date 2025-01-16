from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import (
    FileViewSet,
    SampleViewSet,
    ReportViewSet,
)

router = DefaultRouter()

# Our main "File" endpoint
router.register(r'files', FileViewSet, basename='files')

# Our minimal "Sample" endpoint for retrieving/updating sample images, etc.
router.register(r'samples', SampleViewSet, basename='sample')

# Our "Report" endpoint for generating reports for files
router.register(r'reports', ReportViewSet, basename='report')


urlpatterns = [
    path('api/', include(router.urls)),
]