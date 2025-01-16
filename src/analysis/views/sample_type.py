from rest_framework.views import APIView
from rest_framework.response import Response
from file.models import Sample
from django.db import models
from common import snake_to_camel, chart_formatter

class SampleTypeAnalysisView(APIView):
    ''' View to get the distribution of sample types. '''
    def get(self, request):
        sample_types = Sample.objects.values("sample_type").annotate(count=models.Count("sample_type"))
        sample_types = chart_formatter(sample_types, "sample_type", "count")
        sample_types = [
            {snake_to_camel(k): v for k, v in sample_type.items()} for sample_type in sample_types
        ]
        return Response(sample_types)