from rest_framework import viewsets
from management.models import Organ, SubOrgan
from management.serializers import OrganSerializer, SubOrganSerializer, SubOrganNamesSerializer
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q 
from common.adapter import camel_to_snake, snake_to_camel

class OrganViewSet(viewsets.ModelViewSet):
    queryset = Organ.objects.all()
    serializer_class = OrganSerializer
    
    allowed_roles = ['data_entry', 'reception', 'specialist', 'consultant']

    def get_queryset(self):
        """
        Optionally restricts the returned organ to a given search term in the query parameters.
        """
        queryset = Organ.objects.all()
        search_name = self.request.query_params.get('name', None)  # Search term from URL query parameters
        
        if search_name:
            queryset = queryset.filter(Q(name__icontains=search_name))  # Perform a case-insensitive search
        
        return queryset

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
    def to_representation(self, instance):
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    # Convert field names from camelCase to snake_case when accepting data from the frontend
    def to_internal_value(self, data):
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)

class SubOrganViewSet(viewsets.ModelViewSet):
    queryset = SubOrgan.objects.all()
    serializer_class = SubOrganSerializer
    allowed_roles = ['data_entry', 'reception', 'specialist', 'consultant']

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
    def to_representation(self, instance):
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    # Convert field names from camelCase to snake_case when accepting data from the frontend
    def to_internal_value(self, data):
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)

class SubOrganNamesViewSet(viewsets.ModelViewSet):
    queryset = SubOrgan.objects.all()
    serializer_class = SubOrganNamesSerializer
    pagination_class = None
    http_method_names = ['get']
    allowed_roles = ['data_entry', 'reception', 'specialist', 'consultant']

     # Convert field names from snake_case to camelCase when sending data to the frontend
    def to_representation(self, instance):
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    # Convert field names from camelCase to snake_case when accepting data from the frontend
    def to_internal_value(self, data):
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)