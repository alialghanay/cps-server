from rest_framework import viewsets
from models import MedicalFacility
from serializers import MedicalFacilitySerializer

class MedicalFacilityViewSet(viewsets.ModelViewSet):
    queryset = MedicalFacility.objects.all()
    serializer_class = MedicalFacilitySerializer