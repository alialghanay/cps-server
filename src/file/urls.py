from rest_framework.routers import DefaultRouter
from .views import FileViewSet, ClinicDataViewSet, DiagnosisViewSet, SampleViewSet

router = DefaultRouter()
router.register(r'files', FileViewSet, basename='file')
router.register(r'clinic-data', ClinicDataViewSet, basename='clinicdata')
router.register(r'diagnoses', DiagnosisViewSet, basename='diagnosis')
router.register(r'samples', SampleViewSet, basename='sample')

urlpatterns = router.urls