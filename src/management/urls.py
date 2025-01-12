from django.urls import path, include
from .views import (
    MedicalFacilityViewSet,
    MedicalFacilityNameViewSet,
    TumorViewSet,
    OrganViewSet,
    SubOrganViewSet,
    SubOrganNamesViewSet,
    SystemsViewSet,
    CytologyViewSet,
    CytologyNamesViewSet,
    DepartmentViewSet,
    DepartmentNamesViewSet,
    CityViewSet,
    NationalViewSet,   
)
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'medical-facility', MedicalFacilityViewSet, basename='medical-facility')
router.register(r'medical-facility-name', MedicalFacilityNameViewSet, basename='medical-facility-name')
router.register(r'department', DepartmentViewSet, basename='department')
router.register(r'department-name', DepartmentNamesViewSet, basename='department-name')
router.register(r'nationality', NationalViewSet, basename='nationality')
router.register(r'city', CityViewSet, basename='city')
router.register(r'tumor', TumorViewSet, basename='tumor')
router.register(r'organ', OrganViewSet, basename='organ')
router.register(r'sub-organ', SubOrganViewSet, basename='sub-organ')
router.register(r'sub-organ-name', SubOrganNamesViewSet, basename='sub-organ-name')
router.register(r'systems', SystemsViewSet, basename='systems')
router.register(r'cytology', CytologyViewSet, basename='cytology')
router.register(r'cytology-name', CytologyNamesViewSet, basename='cytology-name')


urlpatterns = [
    path('api/', include(router.urls)),
]