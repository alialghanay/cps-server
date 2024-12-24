from rest_framework import viewsets
from management.models import System
from management.serializers import SystemsSerializer

class SystemsViewSet(viewsets.ModelViewSet):
    queryset = System.objects.all()
    serializer_class = SystemsSerializer