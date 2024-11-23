from django.urls import path, include
from views import MedicalFacilityViewSet, TumorViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'medical-facility', MedicalFacilityViewSet, basename='admin')
router.register(r'tumor', TumorViewSet, basename='reception')


urlpatterns = [
    path('api/', include(router.urls)),
]