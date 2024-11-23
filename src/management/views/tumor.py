from rest_framework import viewsets
from models import Tumor
from serializers import TumorSerializer

class TumorViewSet(viewsets.ModelViewSet):
    queryset = Tumor.objects.all()
    serializer_class = TumorSerializer