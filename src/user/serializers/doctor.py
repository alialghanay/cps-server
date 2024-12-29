from rest_framework import serializers
from user.models import Doctor

class DoctorSerializer(serializers.ModelSerializer):
    ''' Serializer for Doctor model '''
    name = serializers.SerializerMethodField()

    class Meta:
        model = Doctor
        fields = [
            'id',
            'username',
            'name',  # Include 'name' explicitly here
            'email',
            'phone_number',
            'address',
            'role',
            'is_active',
            'first_name',
            'middle_name',
            'last_name',
            'password',
        ]
        extra_kwargs = {
            'password': {'write_only': True, 'required': False},
            'first_name': {'write_only': True},
            'middle_name': {'write_only': True},
            'last_name': {'write_only': True},
        }

    def get_name(self, obj):
        """Concatenate first_name, middle_name, and last_name to create full name."""
        return f"{obj.first_name} {obj.middle_name} {obj.last_name}"

    def create(self, validated_data):
        """Handle password hashing during creation."""
        password = validated_data.pop('password', None)  
        user = super().create(validated_data)  
        if password:
            user.set_password(password)  
            user.save()
        return user

    def update(self, instance, validated_data):
        """Exclude the password field from updates."""
        validated_data.pop('password', None)
        return super().update(instance, validated_data)

    def validate(self, data):
        """Customize validation for the password field."""
        if self.instance:  # This is an update request
            data.pop('password', None)  # Remove the password field if it exists
        else:  # This is a create request
            if 'password' not in data:
                raise serializers.ValidationError({"password": "This field is required."})
        return data