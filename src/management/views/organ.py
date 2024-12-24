from rest_framework import viewsets
from management.models import Organ, SubOrgan
from management.serializers import OrganSerializer, SubOrganSerializer

class OrganViewSet(viewsets.ModelViewSet):
    queryset = Organ.objects.all()
    serializer_class = OrganSerializer

class SubOrganViewSet(viewsets.ModelViewSet):
    queryset = SubOrgan.objects.all()
    serializer_class = SubOrganSerializer