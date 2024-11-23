from rest_framework import serializers
from models import MedicalFacility

class MedicalFacilitySerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalFacility
        fields = '__all__'