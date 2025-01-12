from rest_framework import viewsets
from management.models import MedicalFacility
from management.serializers import MedicalFacilitySerializer, MedicalFacilityNameSerializer
from rest_framework.response import Response
from rest_framework import status
from core.adapter import camel_to_snake, snake_to_camel
from rest_framework.filters import SearchFilter
from django.contrib.postgres.search import TrigramSimilarity
from django.db.models import Q

class MedicalFacilityViewSet(viewsets.ModelViewSet):
    queryset = MedicalFacility.objects.all().order_by('id')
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
     # Convert field names from snake_case to camelCase when sending data to the frontend
    
    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())

        # Search logic for 'name' query parameter
        search_query = request.query_params.get('name', None)
        if search_query:
            queryset = queryset.filter(Q(name__icontains=search_query))

        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
    
    def to_representation(self, instance):
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    # Convert field names from camelCase to snake_case when accepting data from the frontend
    def to_internal_value(self, data):
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)
    
class MedicalFacilityNameViewSet(viewsets.ModelViewSet):
    queryset = MedicalFacility.objects.all().order_by('id')
    serializer_class = MedicalFacilityNameSerializer
    http_method_names = ['get']
    pagination_class = None
    
    def to_representation(self, instance):
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    # Convert field names from camelCase to snake_case when accepting data from the frontend
    def to_internal_value(self, data):
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)