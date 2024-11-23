from django.urls import path, include
from views import AdminViewSet, ReceptionViewSet, DoctorViewSet, PatientViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'admins', AdminViewSet, basename='admin')
router.register(r'receptions', ReceptionViewSet, basename='reception')
router.register(r'doctors', DoctorViewSet, basename='doctor')
router.register(r'patients', PatientViewSet, basename='patient')

urlpatterns = [
    path('api/', include(router.urls)),
]