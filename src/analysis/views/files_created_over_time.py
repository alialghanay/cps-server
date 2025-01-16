from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models.functions import TruncDay
from django.db.models import Count
from file.models import File
from common import snake_to_camel, chart_formatter

class FilesCreatedOverTimeView(APIView):
    ''' View to get the number of files created over time. '''
    def get(self, request):
        files_over_time = (
            File.objects.annotate(date_created=TruncDay("created_at"))
            .values("date_created")
            .annotate(count=Count("id"))
            .order_by("date_created")
        ) 
        files_over_time = chart_formatter(files_over_time, "date_created", "count")
        files_over_time = [
            {snake_to_camel(k): v for k, v in file.items()} for file in files_over_time
        ]
        return Response(files_over_time)
    