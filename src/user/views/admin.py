from rest_framework import viewsets
from models import User
from serializers import UserSerializer
from permissions import IsAdmin

class AdminViewSet(viewsets.ModelViewSet):
    queryset = User.objects.filter(role='admin')
    serializer_class = UserSerializer
    permission_classes = [IsAdmin]