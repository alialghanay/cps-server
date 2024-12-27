from rest_framework import serializers
from management.models import National

class NationalSerializer(serializers.ModelSerializer):
    class Meta:
        model = National
        fields = '__all__'