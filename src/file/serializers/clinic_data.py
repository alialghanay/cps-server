from rest_framework import serializers
from file.models import ClinicData
from common.adapter import camel_to_snake, snake_to_camel
from django.db.models import Model  # Import the correct Model base class

class ClinicDataSerializer(serializers.ModelSerializer):
    medical_facility_name = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = ClinicData
        fields = "__all__"

    def get_medical_facility_name(self, obj):
        """Get the name of the associated medical facility."""
        return obj.medical_facility.name if obj.medical_facility else None

    def to_representation(self, instance):
        """
        Convert field names to camelCase for frontend compatibility.
        """
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    def to_internal_value(self, data):
        """
        Convert camelCase keys from the input data to snake_case for backend compatibility.
        """
        data = {camel_to_snake(k): v for k, v in data.items()}

        # Convert related model instances to their primary key values if necessary
        data = self._convert_instances_to_ids(data, ["medical_facility", "department"])
        return super().to_internal_value(data)

    def _convert_instances_to_ids(self, data, fields):
        """
        Convert model instances in the specified fields to their primary key values.
        """
        for field in fields:
            if isinstance(data.get(field), Model):  # Use the correct Model class
                data[field] = data[field].id
        return data