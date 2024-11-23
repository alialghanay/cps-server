from rest_framework import viewsets
from models import User
from serializers import UserSerializer
from permissions import IsPatient

class PatientViewSet(viewsets.ModelViewSet):
    queryset = User.objects.filter(role='patient')
    serializer_class = UserSerializer
    permission_classes = [IsPatient]