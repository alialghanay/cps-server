from rest_framework import viewsets
from models import User
from serializers import UserSerializer
from permissions import IsReception

class ReceptionViewSet(viewsets.ModelViewSet):
    queryset = User.objects.filter(role='reception')
    serializer_class = UserSerializer
    permission_classes = [IsReception]