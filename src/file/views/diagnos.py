from rest_framework import viewsets
from file.models import Diagnosis
from file.serializers import DiagnosisSerializer

class DiagnosisViewSet(viewsets.ModelViewSet):
    queryset = Diagnosis.objects.all()
    serializer_class = DiagnosisSerializer

    def get_serializer_context(self):
        """Pass request context to the serializer."""
        return {'request': self.request}