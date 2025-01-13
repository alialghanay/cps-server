from rest_framework import serializers
from django.contrib.contenttypes.models import ContentType
from file.models import Diagnosis
from user.models import Employee, Doctor
from core.adapter import camel_to_snake, snake_to_camel

class DiagnosisSerializer(serializers.ModelSerializer):
    # Add a custom field for `data_entry`
    data_entry = serializers.SerializerMethodField()


    def get_data_entry(self, obj):
        """Retrieve the `data_entry` (GenericForeignKey object)."""
        if obj.data_entry:
            # Return serialized representation of the data_entry object
            return {
                "id": obj.data_entry.id,
                "username": obj.data_entry.username,
                "email": obj.data_entry.email,
                "role": (
                    "Employee" if isinstance(obj.data_entry, Employee) else
                    "Doctor" if isinstance(obj.data_entry, Doctor) else
                    "Unknown"
                ),
            }
        return None

    def create(self, validated_data):
        """Handle dynamic assignment of content_type and object_id for data_entry."""
        request = self.context.get('request')
        user = request.user

        # Determine the `content_type` and `object_id` based on the user type
        if user.is_admin() or user.is_data():
            validated_data['content_type'] = ContentType.objects.get_for_model(Employee)
        elif user.is_doctor():
            validated_data['content_type'] = ContentType.objects.get_for_model(Doctor)
        else:
            raise serializers.ValidationError({"detail": "Invalid user type for data entry."})

        validated_data['object_id'] = user.id  # Use the authenticated user's ID
        return super().create(validated_data)
     # Convert field names from snake_case to camelCase when sending data to the frontend
    def to_representation(self, instance):
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    # Convert field names from camelCase to snake_case when accepting data from the frontend
    def to_internal_value(self, data):
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)
    
    class Meta:
        model = Diagnosis
        exclude = ['content_type', 'object_id']  # Exclude the internal GenericForeignKey fields
    