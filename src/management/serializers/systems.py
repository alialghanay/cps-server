from rest_framework import serializers
from management.models import System

class SystemsSerializer(serializers.ModelSerializer):
    class Meta:
        model = System
        fields = '__all__'