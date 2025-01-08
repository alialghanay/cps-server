from rest_framework import serializers
from user.models import Admin, Reception
from core.adapter import camel_to_snake, snake_to_camel

class StaffSerializer(serializers.Serializer):
    """Serializer for Admin and Reception combined."""
    id = serializers.IntegerField()
    username = serializers.CharField()
    name = serializers.SerializerMethodField()
    role = serializers.SerializerMethodField()
    email = serializers.EmailField()
    is_active = serializers.BooleanField()

    def get_name(self, obj):
        """Return the full name based on first and last name."""
        return f"{obj.first_name} {obj.last_name}".strip()

    def get_role(self, obj):
        """Return the role of the user (Admin or Reception)."""
        if isinstance(obj, Admin):
            return "Admin"
        elif isinstance(obj, Reception):
            return "Reception"
    # Convert field names from snake_case to camelCase when sending data to the frontend
    def to_representation(self, instance):
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    # Convert field names from camelCase to snake_case when accepting data from the frontend
    def to_internal_value(self, data):
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)