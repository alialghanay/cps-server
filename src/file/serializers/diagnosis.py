from rest_framework import serializers
from file.models import Diagnosis
from management.models import Tumor
from common.adapter import camel_to_snake, snake_to_camel

class DiagnosisSerializer(serializers.ModelSerializer):
    """
    Serializer for the Diagnosis model.
    """
    tumor_type = serializers.PrimaryKeyRelatedField(queryset=Tumor.objects.all(), required=True)
    
    class Meta:
        model = Diagnosis
        fields = "__all__"
        read_only_fields = ["id", "timestamp", "is_approved"]

    def to_representation(self, instance):
        """
        Convert field names to camelCase for frontend compatibility.
        """
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    def to_internal_value(self, data):
        """
        Convert camelCase keys from the input data to snake_case for backend compatibility,
        and handle related model instance conversions to primary keys.
        """
        data = {camel_to_snake(k): v for k, v in data.items()}

        # Convert Tumor instance to its primary key if necessary
        if isinstance(data.get("toummor_type"), Tumor):
            data["toummor_type"]= data["toummor_type"].id

        return super().to_internal_value(data)