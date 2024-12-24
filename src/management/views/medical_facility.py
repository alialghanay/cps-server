from rest_framework import viewsets
from management.models import MedicalFacility
from management.serializers import MedicalFacilitySerializer

class MedicalFacilityViewSet(viewsets.ModelViewSet):
    queryset = MedicalFacility.objects.all()
    serializer_class = MedicalFacilitySerializer