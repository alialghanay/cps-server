from rest_framework import serializers
from file.models import File, ClinicData, Diagnosis, Sample
from user.serializers import PatientSerializer
from file.serializers import ClinicDataSerializer, DiagnosisSerializer, SampleSerializer
from django.contrib.contenttypes.models import ContentType
from user.models import Admin, Doctor, Reception, Patient
from core.adapter import camel_to_snake, snake_to_camel


class FileSerializer(serializers.ModelSerializer):
    created_by = serializers.SerializerMethodField()
    updated_by = serializers.SerializerMethodField()
    status = serializers.CharField(read_only=True)
    file_no = serializers.CharField(read_only=True)

    # Nested serializers for related fields
    patient = PatientSerializer()
    clinic_data = ClinicDataSerializer()
    diagnosis = DiagnosisSerializer(allow_null=True, required=False)
    sample = SampleSerializer(many=True)

    def get_created_by(self, obj):
        """Retrieve the user associated with the file."""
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

    def get_updated_by(self, obj):
        """Retrieve the last user who updated the file."""
        if obj.updated_by:
            return {
                "id": obj.updated_by.id,
                "username": obj.updated_by.username,
                "email": obj.updated_by.email,
            }
        return None

    def create(self, validated_data):
        patient_data = validated_data.pop('patient')
        clinic_data_data = validated_data.pop('clinic_data')
        diagnosis_data = validated_data.pop('diagnosis', None)
        sample_data = validated_data.pop('sample', [])

        # Convert model instances to primary key values
        patient_data['nationality'] = patient_data['nationality'].id
        patient_data['city'] = patient_data['city'].id
        patient_data['residence'] = patient_data['residence'].id

        # Handle Patient using PatientSerializer
        patient_serializer = PatientSerializer(data=patient_data)
        patient_serializer.is_valid(raise_exception=True)
        patient = patient_serializer.save()
        generated_password = patient_serializer._generated_password  # Get the generated password
        # Handle ClinicData
        clinic_data = ClinicData.objects.create(**clinic_data_data)

        # Handle Diagnosis
        diagnosis = None
        if diagnosis_data:
            diagnosis = Diagnosis.objects.create(**diagnosis_data)

        # Handle the sample data
        sample_objs = [Sample.objects.create(**sample) for sample in sample_data]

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
        validated_data['updated_by'] = user  # Set the `updated_by` field to the current user

        # Create the File object
        file = File.objects.create(patient=patient, clinic_data=clinic_data, diagnosis=diagnosis, **validated_data)

        # Add many-to-many samples
        file.sample.set(sample_objs)

        # Attach the password to the serializer context for inclusion in the response
        self.context['generated_password'] = generated_password

        return file

    def update(self, instance, validated_data):
        patient_data = validated_data.pop('patient', None)
        clinic_data_data = validated_data.pop('clinic_data', None)
        diagnosis_data = validated_data.pop('diagnosis', None)
        sample_data = validated_data.pop('sample', [])

         # Convert model instances to primary key values
        patient_data['nationality'] = patient_data['nationality'].id
        patient_data['city'] = patient_data['city'].id
        patient_data['residence'] = patient_data['residence'].id

        # Update Patient
        if patient_data:
            patient_serializer = PatientSerializer(instance.patient, data=patient_data)
            patient_serializer.is_valid(raise_exception=True)
            patient_serializer.save()

        # Update ClinicData
        if clinic_data_data:
            for attr, value in clinic_data_data.items():
                setattr(instance.clinic_data, attr, value)
            instance.clinic_data.save()

        # Update Diagnosis
        if diagnosis_data:
            for attr, value in diagnosis_data.items():
                setattr(instance.diagnosis, attr, value)
            instance.diagnosis.save()

        # Update Samples
        if sample_data:
            sample_objs = [Sample.objects.create(**sample) for sample in sample_data]
            instance.sample.set(sample_objs)

        # Update `updated_by` field to the current user
        request = self.context.get('request')
        user = request.user
        instance.updated_by = user

        # Update other fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()
        return instance

    def to_representation(self, instance):
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    def to_internal_value(self, data):
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)

    class Meta:
        model = File
        exclude = ["content_type", "object_id"]