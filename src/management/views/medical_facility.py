from rest_framework import viewsets
from management.models import MedicalFacility
from management.serializers import MedicalFacilitySerializer, MedicalFacilityNameSerializer
from rest_framework.response import Response
from rest_framework import status
from common.adapter import camel_to_snake, snake_to_camel
from rest_framework.filters import SearchFilter
from django.db.models import Q
from rest_framework.permissions import IsAuthenticated
from user.permissions import IsDoctor, IsEmployeeRole

class MedicalFacilityViewSet(viewsets.ModelViewSet):
    queryset = MedicalFacility.objects.all().order_by('id')
    serializer_class = MedicalFacilitySerializer
    filter_backends = [SearchFilter]
    search_fields = ['name', 'address', 'type']
    allowed_permissions = ['admin', 'consultant']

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
    
    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.query_params.get('search', None)
        if search:
            search_terms = search.split()
            query = Q()
            for term in search_terms:
                query |= Q(name__icontains=term) | Q(address__icontains=term) | Q(type__icontains=term)
            queryset = queryset.filter(query)
        return queryset
    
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