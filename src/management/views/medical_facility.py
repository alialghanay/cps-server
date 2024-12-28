from rest_framework import viewsets
from management.models import MedicalFacility
from management.serializers import MedicalFacilitySerializer
from rest_framework.response import Response
from rest_framework import status

class MedicalFacilityViewSet(viewsets.ModelViewSet):
    queryset = MedicalFacility.objects.all()
    serializer_class = MedicalFacilitySerializer

    def create(self, request, *args, **kwargs):
        # Handle bulk creation of nationalities
        if isinstance(request.data, list):
            serializer = self.get_serializer(data=request.data, many=True)
        else:
            serializer = self.get_serializer(data=request.data)

        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)