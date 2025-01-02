from rest_framework import viewsets
from file.models import Sample
from file.serializers import SampleSerializer

class SampleViewSet(viewsets.ModelViewSet):
    queryset = Sample.objects.all()
    serializer_class = SampleSerializer