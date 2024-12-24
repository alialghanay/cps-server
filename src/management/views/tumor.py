from rest_framework import viewsets
from management.models import Tumor
from management.serializers import TumorSerializer

class TumorViewSet(viewsets.ModelViewSet):
    queryset = Tumor.objects.all()
    serializer_class = TumorSerializer