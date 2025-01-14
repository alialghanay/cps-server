from rest_framework import serializers
from user.models import Employee  # Assuming Employee is the new model for all employee types
from common.adapter import camel_to_snake, snake_to_camel


class EmployeeSerializer(serializers.ModelSerializer):
    """Unified serializer for all employee roles (Admin, Reception, DataEntry, etc.)."""
    name = serializers.SerializerMethodField()

    class Meta:
        model = Employee  # Use the unified Employee model
        fields = [
            "id",
            "last_login",
            "is_superuser",
            "username",
            "name",
            "email",
            "is_active",
            "date_joined",
            "first_name",
            "last_name",
            "role",  # Added to indicate the employee's role
            "password",
        ]
        extra_kwargs = {
            "password": {"write_only": True},
            "first_name": {"write_only": True},
            "last_name": {"write_only": True},
        }

    def __init__(self, *args, **kwargs):
        """Dynamically set the `required` property of the password field."""
        super().__init__(*args, **kwargs)
        if self.context.get("request") and self.context["request"].method in ["PUT", "PATCH"]:
            # Make password optional for updates
            self.fields["password"].required = False
        else:
            # Ensure password is required for creation
            self.fields["password"].required = True

    def get_name(self, obj):
        """Concatenate first_name and last_name to create full_name."""
        return f"{obj.first_name} {obj.last_name}".strip()

    def create(self, validated_data):
        """Handle password hashing during creation."""
        password = validated_data.pop("password", None)  # Extract the password
        user = super().create(validated_data)  # Create the user without a password
        if password:
            user.set_password(password)  # Hash the password
            user.save()  # Save the user with the hashed password
        return user

    def update(self, instance, validated_data):
        """Exclude the password field from updates."""
        validated_data.pop("password", None)  # Ignore password during update
        return super().update(instance, validated_data)

    def to_representation(self, instance):
        """Convert field names from snake_case to camelCase for the frontend."""
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    def to_internal_value(self, data):
        """Convert field names from camelCase to snake_case for the backend."""
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)

class EmployeeNamesSerializer(serializers.ModelSerializer):
    """Serializer for retrieving only the names of all employees."""
    name = serializers.SerializerMethodField()

    class Meta:
        model = Employee
        fields = ["id", "name"]

    def get_name(self, obj):
        """Concatenate first_name and last_name to create full_name."""
        return f"{obj.first_name} {obj.last_name}".strip()

    def to_representation(self, instance):
        """Convert field names from snake_case to camelCase for the frontend."""
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    def to_internal_value(self, data):
        """Convert field names from camelCase to snake_case for the backend."""
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)