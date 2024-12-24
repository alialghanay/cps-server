from rest_framework import serializers
from management.models import MedicalFacility

class MedicalFacilitySerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalFacility
        fields = '__all__'