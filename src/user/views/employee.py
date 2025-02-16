from rest_framework import viewsets
from rest_framework.filters import SearchFilter
from user.models import Employee
from user.serializers import EmployeeSerializer, EmployeeNamesSerializer
from user.permissions import IsEmployeeRole
from django.db.models import Q
from rest_framework.permissions import IsAuthenticated

class EmployeeViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing employees.
    """
    queryset = Employee.objects.all().order_by("id")
    serializer_class = EmployeeSerializer
    permission_classes = [IsEmployeeRole]
    filter_backends = [SearchFilter]
    search_fields = ['first_name', 'last_name', 'username', 'email']

    # Define allowed roles for this viewset
    allowed_roles = ['admin']  # Allow admin roles

    def perform_create(self, serializer):
        # Directly save the serializer; password will be hashed in the serializer
        serializer.save()

    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.query_params.get('search', None)
        if search:
            search_terms = search.split()
            query = Q()
            for term in search_terms:
                query |= Q(first_name__icontains=term) | Q(last_name__icontains=term) | Q(username__icontains=term) | Q(email__icontains=term)
            queryset = queryset.filter(query)
        return queryset

class DataEntryNamesViewSet(viewsets.ModelViewSet):
    """
    ViewSet for retrieving data entry employee names.
    """
    queryset = Employee.objects.filter(role__in=['data_entry']).order_by('id')
    permission_classes = [IsAuthenticated]
    serializer_class = EmployeeNamesSerializer
    allowed_roles = ['admin', 'consultant', 'specialist']
    http_method_names = ['get']
    pagination_class = None