from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Count
from file.models import Diagnosis
from django.db import models
from common import snake_to_camel, chart_formatter

class TumorDistributionView(APIView):
    ''' View to get the distribution of tumor types. '''
    def get(self, request):
        
        tumor_distribution = (
            Diagnosis.objects.values("tumor_type__name")  
            .annotate(count=models.Count("tumor_type"))  
            .order_by("-count") 
        )

        formatted_data = [
            {"tumor_type": item["tumor_type__name"], "count": item["count"]}
            for item in tumor_distribution
        ]

        formatted_data = chart_formatter(formatted_data, "tumor_type", "count")
        
        formatted_data = [
            {snake_to_camel(k): v for k, v in item.items()} for item in formatted_data
        ]

        
        return Response(formatted_data)