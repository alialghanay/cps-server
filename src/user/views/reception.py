from rest_framework import viewsets
from user.models import Reception
from user.serializers import ReceptionSerializer
from user.permissions import IsReception

class ReceptionViewSet(viewsets.ModelViewSet):
    # Querying the Reception model directly
    queryset = Reception.objects.all()
    serializer_class = ReceptionSerializer
    permission_classes = [IsReception]