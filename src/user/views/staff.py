from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated
from user.models import Admin, Reception
from user.serializers import StaffSerializer
from user.permissions import IsAdmin
from django.db.models import Q

class StaffListView(APIView):
    """
    API view to retrieve both Admins and Receptions as staff, with default pagination.
    """
    permission_classes = [IsAuthenticated, IsAdmin]

    def get(self, request, *args, **kwargs):
        # Retrieve the search query
        search_query = request.query_params.get('name', None)

        # Apply search filter to each model separately
        admins = Admin.objects.all().order_by('id')
        receptions = Reception.objects.all().order_by('id')

        if search_query:
            admins = admins.filter(
                Q(first_name__icontains=search_query) |
                Q(last_name__icontains=search_query)
            )
            receptions = receptions.filter(
                Q(first_name__icontains=search_query) |
                Q(last_name__icontains=search_query)
            )

        # Combine the two querysets
        staff = list(admins) + list(receptions)

        # Apply pagination
        paginator = PageNumberPagination()
        paginated_staff = paginator.paginate_queryset(staff, request, view=self)

        # Serialize paginated staff
        serializer = StaffSerializer(paginated_staff, many=True)

        # Return the paginated response
        return paginator.get_paginated_response(serializer.data)