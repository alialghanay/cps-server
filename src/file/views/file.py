from file.models import File
from file.serializers import FileSerializer
from rest_framework import viewsets

class FileViewSet(viewsets.ModelViewSet):
    queryset = File.objects.all()
    serializer_class = FileSerializer
    
    def get_serializer_context(self):
        """Pass request context to the serializer."""
        return {'request': self.request}