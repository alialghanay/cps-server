from rest_framework import viewsets
from models import User
from serializers import UserSerializer
from permissions import IsDoctor

class DoctorViewSet(viewsets.ModelViewSet):
    queryset = User.objects.filter(role='doctor')
    serializer_class = UserSerializer
    permission_classes = [IsDoctor]
