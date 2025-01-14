from rest_framework import viewsets
from management.models import System
from management.serializers import SystemsSerializer
from common.adapter import camel_to_snake, snake_to_camel

class SystemsViewSet(viewsets.ModelViewSet):
    queryset = System.objects.all()
    serializer_class = SystemsSerializer
     # Convert field names from snake_case to camelCase when sending data to the frontend
    def to_representation(self, instance):
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    # Convert field names from camelCase to snake_case when accepting data from the frontend
    def to_internal_value(self, data):
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)