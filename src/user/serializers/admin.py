from rest_framework import serializers
from user.models import Admin

class AdminSerializer(serializers.ModelSerializer):
    """Serializer for Admin model."""
    name = serializers.SerializerMethodField()

    class Meta:
        model = Admin
        fields = [
            "id",
            "last_login",
            "is_superuser",
            "username",
            "name",
            "email",
            "is_active",
            "date_joined",
        ]

    def get_name(self, obj):
        """Concatenate first_name and last_name to create full_name."""
        return f"{obj.first_name} {obj.last_name}".strip()