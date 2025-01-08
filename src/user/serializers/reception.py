from rest_framework import serializers
from user.models import Reception
from core.adapter import camel_to_snake, snake_to_camel

class ReceptionSerializer(serializers.ModelSerializer):
    ''' Serializer for Reception model '''
    name = serializers.SerializerMethodField()

    class Meta:
        model = Reception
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
            "password",  # Include password for write operations
        ]
        extra_kwargs = {
            'password': {'write_only': True},
            'first_name': {'write_only': True},
            'last_name': {'write_only': True},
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
        return f'{obj.first_name} {obj.last_name}'

    def create(self, validated_data):
        password = validated_data.pop('password', None)  # Extract the password
        user = super().create(validated_data)  # Create the user without a password
        if password:
            user.set_password(password)  # Hash the password
            user.save()  # Save the user with the hashed password
        return user

    def update(self, instance, validated_data):
        """Exclude the password field from updates."""
        # Remove 'password' from the validated data
        validated_data.pop('password', None)

        # Use the parent class's update method to handle other fields
        return super().update(instance, validated_data)
    # Convert field names from snake_case to camelCase when sending data to the frontend
    def to_representation(self, instance):
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    # Convert field names from camelCase to snake_case when accepting data from the frontend
    def to_internal_value(self, data):
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)