from rest_framework import viewsets
from management.models import Cytology
from management.serializers import CytologySerializer

class CytologyViewSet(viewsets.ModelViewSet):
    queryset = Cytology.objects.all()
    serializer_class = CytologySerializer