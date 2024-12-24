from rest_framework import viewsets
from user.models import Patient
from user.serializers import PatientSerializer
from user.permissions import IsPatient

class PatientViewSet(viewsets.ModelViewSet):
    # Querying the Patient model directly
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [IsPatient]
