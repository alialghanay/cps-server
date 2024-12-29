from rest_framework import serializers
from user.models import Reception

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
            'password': {'write_only': True, 'required': False},
            'first_name': {'write_only': True},
            'last_name': {'write_only': True},
        }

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