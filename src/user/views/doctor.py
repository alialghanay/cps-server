from rest_framework import viewsets
from user.models import Doctor
from user.serializers import DoctorSerializer
from user.permissions import IsDoctor
from rest_framework.permissions import IsAuthenticated
from rest_framework.filters import SearchFilter
from django.contrib.postgres.search import TrigramSimilarity
from django.db.models import Q
from rest_framework.response import Response

class DoctorViewSet(viewsets.ModelViewSet):
    # Querying the Doctor model directly
    queryset = Doctor.objects.all().order_by('id')
    serializer_class = DoctorSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [SearchFilter]
    search_fields = ['first_name', 'last_name', 'username', 'email']
    allowed_roles = ['admin']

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