from rest_framework import viewsets
from management.models import National
from management.serializers import NationalSerializer

class NationalViewSet(viewsets.ModelViewSet):
    queryset = National.objects.all()
    serializer_class = NationalSerializer