from rest_framework.response import Response
from rest_framework import status, viewsets
from management.models import National
from management.serializers import NationalSerializer

class NationalViewSet(viewsets.ModelViewSet):
    queryset = National.objects.all()
    serializer_class = NationalSerializer

    def create(self, request, *args, **kwargs):
        # Handle bulk creation of nationalities
        if isinstance(request.data, list):
            serializer = self.get_serializer(data=request.data, many=True)
        else:
            serializer = self.get_serializer(data=request.data)

        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)