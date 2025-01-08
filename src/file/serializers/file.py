from rest_framework import serializers
from file.models import File, ClinicData, Diagnosis, Sample
from django.contrib.contenttypes.models import ContentType
from user.models import Admin, Doctor, Reception, Patient
from core.adapter import camel_to_snake, snake_to_camel

class FileSerializer(serializers.ModelSerializer):
    
    created_by = serializers.SerializerMethodField()  # Use a custom method to dynamically populate 'user'
    
    patient = serializers.PrimaryKeyRelatedField(queryset=Patient.objects.all(), required=False)  # Use ID
    
    # Use ID for foreign keys
    clinic_data = serializers.PrimaryKeyRelatedField(queryset=ClinicData.objects.all(), required=False)
    
    diagnosis = serializers.PrimaryKeyRelatedField(queryset=Diagnosis.objects.all(), required=False)
    
    sample = serializers.PrimaryKeyRelatedField(queryset=Sample.objects.all(), many=True, required=False)


    def get_created_by(self, obj):
        """Retrieve the user associated with the file (similar to data_entry logic)."""
        # Return relevant user information (id, username, etc.)
        if obj.created_by:
            return {
                "id": obj.created_by.id,
                "username": obj.created_by.username,
                "email": obj.created_by.email,
                "role": (
                    "Admin" if isinstance(obj.created_by, Admin) else
                    "Doctor" if isinstance(obj.created_by, Doctor) else
                    "Reception" if isinstance(obj.created_by, Reception) else
                    "Unknown"
                ),
            }
        return None

    def create(self, validated_data):
        sample_data = validated_data.pop('sample', [])
        
        # Get the current authenticated user
        request = self.context.get('request')
        user = request.user

        # Determine the `content_type` and `object_id` based on the user type
        if user.is_admin():
            validated_data['content_type'] = ContentType.objects.get_for_model(Admin)
        elif user.is_doctor():
            validated_data['content_type'] = ContentType.objects.get_for_model(Doctor)
        elif user.is_reception():
            validated_data['content_type'] = ContentType.objects.get_for_model(Reception)
        else:
            raise serializers.ValidationError({"detail": "Invalid user type for data entry."})

        validated_data['object_id'] = user.id  # Use the authenticated user's ID

        # Create the File object
        file = File.objects.create(**validated_data)

        # Add many-to-many samples
        file.sample.set(sample_data)

        return file
     # Convert field names from snake_case to camelCase when sending data to the frontend
    def to_representation(self, instance):
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    # Convert field names from camelCase to snake_case when accepting data from the frontend
    def to_internal_value(self, data):
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)
    
    class Meta:
        model = File
        exclude = ["content_type", "object_id"]