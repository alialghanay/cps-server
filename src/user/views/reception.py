from rest_framework import viewsets
from user.models import Reception
from user.serializers import ReceptionSerializer
from user.permissions import IsReception
from django.contrib.auth.hashers import make_password

class ReceptionViewSet(viewsets.ModelViewSet):
    # Querying the Reception model directly
    queryset = Reception.objects.all()
    serializer_class = ReceptionSerializer
    permission_classes = [IsReception]

    def perform_create(self, serializer):
        # Directly save the serializer; password will be hashed in the serializer
        serializer.save()