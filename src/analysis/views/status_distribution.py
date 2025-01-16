from rest_framework.views import APIView
from rest_framework.response import Response
from file.models import File
from django.db import models
from common import snake_to_camel, chart_formatter

class StatusDistributionView(APIView):
    ''' View to get the distribution of file statuses. '''
    def get(self, request):
        statuses = File.objects.values("status").annotate(count=models.Count("status"))
        statuses = chart_formatter(statuses, "status", "count")
        statuses = [
            {snake_to_camel(k): v for k, v in status.items()} for status in statuses
        ]
        return Response(statuses)