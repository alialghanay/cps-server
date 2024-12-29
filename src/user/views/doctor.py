from rest_framework import viewsets
from user.models import Doctor
from user.serializers import DoctorSerializer
from user.permissions import IsDoctor

class DoctorViewSet(viewsets.ModelViewSet):
    # Querying the Doctor model directly
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [IsDoctor]

    def perform_create(self, serializer):
        # Directly save the serializer; password will be hashed in the serializer
        serializer.save()