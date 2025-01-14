from rest_framework import viewsets
from management.models import Tumor
from management.serializers import TumorSerializer
from common.adapter import camel_to_snake, snake_to_camel

class TumorViewSet(viewsets.ModelViewSet):
    queryset = Tumor.objects.all()
    serializer_class = TumorSerializer
    pagination_class = None
     # Convert field names from snake_case to camelCase when sending data to the frontend
    def to_representation(self, instance):
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    # Convert field names from camelCase to snake_case when accepting data from the frontend
    def to_internal_value(self, data):
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)