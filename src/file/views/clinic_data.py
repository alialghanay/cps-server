from rest_framework import viewsets
from models import ClinicData
from serializers import  ClinicDataSerializer

class ClinicDataViewSet(viewsets.ModelViewSet):
    queryset = ClinicData.objects.all()
    serializer_class = ClinicDataSerializer