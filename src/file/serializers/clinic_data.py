from rest_framework import serializers
from file.models import  ClinicData

class ClinicDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClinicData
        fields = '__all__'
