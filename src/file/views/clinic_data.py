from rest_framework import viewsets
from file.models import ClinicData
from file.serializers import  ClinicDataSerializer

class ClinicDataViewSet(viewsets.ModelViewSet):
    queryset = ClinicData.objects.all()
    serializer_class = ClinicDataSerializer