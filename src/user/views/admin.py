from rest_framework import viewsets
from user.models import Admin
from user.serializers import AdminSerializer
from user.permissions import IsAdmin

class AdminViewSet(viewsets.ModelViewSet):
    # Now querying for Admin model directly, no need for role filtering
    queryset = Admin.objects.all()  # Admins are directly retrieved here
    serializer_class = AdminSerializer
    permission_classes = [IsAdmin]

    def perform_create(self, serializer):
        # Directly save the serializer; password will be hashed in the serializer
        serializer.save()