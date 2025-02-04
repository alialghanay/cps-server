from rest_framework import viewsets
from rest_framework.permissions import IsAdminUser
from analysis.models import ActivityLog
from analysis.serializers import ActivityLogSerializer

class ActivityLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ActivityLog.objects.all().order_by("-timestamp")
    serializer_class = ActivityLogSerializer
    permission_classes = [IsAdminUser]  