from django.urls import path, include
from .views import (
    MedicalFacilityViewSet,
    TumorViewSet,
    SubOrganViewSet,
    OrganViewSet,
    SystemsViewSet,
    CytologyViewSet,
    DepartmentViewSet,
    CityViewSet,
    NationalViewSet,   
)
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'medical-facility', MedicalFacilityViewSet, basename='medical-facility')
router.register(r'department', DepartmentViewSet, basename='department')
router.register(r'nationality', NationalViewSet, basename='nationality')
router.register(r'city', CityViewSet, basename='city')
router.register(r'tumor', TumorViewSet, basename='tumor')
router.register(r'sub-organ', SubOrganViewSet, basename='sub-organ')
router.register(r'organ', OrganViewSet, basename='organ')
router.register(r'systems', SystemsViewSet, basename='systems')
router.register(r'cytology', CytologyViewSet, basename='cytology')


urlpatterns = [
    path('api/', include(router.urls)),
]