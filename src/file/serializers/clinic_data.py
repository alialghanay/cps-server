from rest_framework import serializers
from file.models import  ClinicData
from common.adapter import camel_to_snake, snake_to_camel

class ClinicDataSerializer(serializers.ModelSerializer):
    medical_facility_name = serializers.SerializerMethodField(read_only=True)
    class Meta:
        model = ClinicData
        fields = '__all__'
    def get_medical_facility_name(self, obj):
        return obj.medical_facility.name if obj.medical_facility else None
     # Convert field names from snake_case to camelCase when sending data to the frontend
    def to_representation(self, instance):
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    # Convert field names from camelCase to snake_case when accepting data from the frontend
    def to_internal_value(self, data):
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)
