from rest_framework import serializers
from management.models import Tumor

class TumorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tumor
        fields = '__all__'