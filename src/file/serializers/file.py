from rest_framework import serializers
from django.contrib.contenttypes.models import ContentType

from file.models import File, Sample
from file.serializers import (
    ClinicDataSerializer,
    SampleSerializer,
    DiagnosisSerializer,
)
from user.serializers import PatientSerializer
from user.models import Employee, Doctor
from common.adapter import camel_to_snake, snake_to_camel


class FileSerializer(serializers.ModelSerializer):
    created_by = serializers.SerializerMethodField()
    updated_by = serializers.SerializerMethodField()

    # Let these nested serializers handle their own create/update logic
    patient = PatientSerializer(required=True)
    clinic_data = ClinicDataSerializer(required=True)
    diagnosis = DiagnosisSerializer(required=False)
    sample = SampleSerializer(many=True, required=False)

    # Read-only for assigned SHO / Data Entry
    assigned_sho = serializers.SerializerMethodField()
    assigned_data_entry = serializers.SerializerMethodField()

    class Meta:
        model = File
        exclude = ["content_type", "object_id"]  # or fields="__all__"

    # -----------------------------------
    # Representation Helpers
    # -----------------------------------
    def to_representation(self, instance):
        data = super().to_representation(instance)
        # Re-inject the patient after the parent's representation
        data["patient"] = self.get_patient(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    def to_internal_value(self, data):
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)

    def get_created_by(self, obj):
        return self._get_user_info(obj.created_by)

    def get_updated_by(self, obj):
        return self._get_user_info(obj.updated_by)

    def _get_user_info(self, user):
        if not user:
            return None
        if isinstance(user, Employee):
            role = "Employee"
        elif isinstance(user, Doctor):
            role = "Doctor"
        else:
            role = "Unknown"
        return {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "role": role,
        }

    def get_patient(self, obj):
        if not obj.patient:
            return None
        serializer = PatientSerializer(obj.patient, context=self.context)
        return serializer.data

    def get_diagnosis(self, obj):
        if not obj.diagnosis:
            return None
        return DiagnosisSerializer(obj.diagnosis).data

    def get_assigned_sho(self, obj):
        if obj.assigned_sho:
            return {
                "id": obj.assigned_sho.id,
                "username": obj.assigned_sho.username,
                "email": obj.assigned_sho.email,
            }
        return None

    def get_assigned_data_entry(self, obj):
        if obj.assigned_data_entry:
            return {
                "id": obj.assigned_data_entry.id,
                "username": obj.assigned_data_entry.username,
                "email": obj.assigned_data_entry.email,
            }
        return None

    # -----------------------------------
    # CREATE / UPDATE
    # -----------------------------------
    def create(self, validated_data):
        """
        Create a new File along with its nested objects (patient, clinic_data, samples).
        """
        user = self.context["request"].user
        content_type = ContentType.objects.get_for_model(Employee if user.is_employee() else Doctor)

        # Extract nested data so we can call child serializers
        patient_data = validated_data.pop("patient")
        clinic_data_data = validated_data.pop("clinic_data")
        samples_data = validated_data.pop("sample", [])

        # Create or update the patient via its serializer
        patient_serializer = PatientSerializer(data=patient_data, context=self.context)
        patient_serializer.is_valid(raise_exception=True)
        patient = patient_serializer.save()

        # Create or update the clinic data via its serializer
        clinic_serializer = ClinicDataSerializer(data=clinic_data_data, context=self.context)
        clinic_serializer.is_valid(raise_exception=True)
        clinic_data = clinic_serializer.save()

        # Build the File instance
        validated_data["content_type"] = content_type
        validated_data["object_id"] = user.id
        validated_data["updated_by"] = user
        file_obj = super().create(validated_data)

        # Attach the newly created patient and clinic_data
        file_obj.patient = patient
        file_obj.clinic_data = clinic_data
        file_obj.save()  # partial save

        # Create samples via SampleSerializer
        self._create_or_update_samples(file_obj, samples_data)

        return file_obj

    def update(self, instance, validated_data):
        """
        Update the File and nested objects (except diagnosis is partially handled here).
        """
        # 1) Patient
        if "patient" in validated_data:
            patient_data = validated_data.pop("patient")
            if instance.patient:
                # Update existing Patient
                patient_serializer = PatientSerializer(
                    instance=instance.patient,
                    data=patient_data,
                    context=self.context
                )
                patient_serializer.is_valid(raise_exception=True)
                patient_serializer.save()
            else:
                # Create new Patient
                patient_serializer = PatientSerializer(data=patient_data, context=self.context)
                patient_serializer.is_valid(raise_exception=True)
                new_patient = patient_serializer.save()
                instance.patient = new_patient

        # 2) Clinic Data
        if "clinic_data" in validated_data:
            clinic_data_data = validated_data.pop("clinic_data")
            if instance.clinic_data:
                # Update existing
                clinic_serializer = ClinicDataSerializer(
                    instance=instance.clinic_data,
                    data=clinic_data_data,
                    context=self.context
                )
                clinic_serializer.is_valid(raise_exception=True)
                clinic_serializer.save()
            else:
                # Create new
                clinic_serializer = ClinicDataSerializer(data=clinic_data_data, context=self.context)
                clinic_serializer.is_valid(raise_exception=True)
                new_clinic = clinic_serializer.save()
                instance.clinic_data = new_clinic

        # 3) Samples
        if "sample" in validated_data:
            samples_data = validated_data.pop("sample")
            self._create_or_update_samples(instance, samples_data, is_update=True)
        
        print("Diagnosis update")
        print(validated_data)
        # 4) Diagnosis
        if "diagnosis" in validated_data:
            # If file is 'ready_download' we block diagnosis modifications
            if instance.status == "ready_download":
                raise serializers.ValidationError("Cannot modify Diagnosis as the File is ready for download.")
            diagnosis_data = validated_data.pop("diagnosis")
            print(diagnosis_data)
            diag_serializer = DiagnosisSerializer(
                    instance=instance.diagnosis,
                    data=diagnosis_data,
                    context=self.context
                )
            diag_serializer.is_valid(raise_exception=True)
            new_diag = diag_serializer.save()
            instance.diagnosis = new_diag
            

        # 5) Update other File fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        # Mark who last updated
        instance.updated_by = self.context["request"].user
        instance.save()
        return instance

    # -----------------------------------
    # Helpers for nested samples
    # -----------------------------------
    def _create_or_update_samples(self, file_obj, samples_data, is_update=False):
        """
        Handle creating, updating, and deleting samples for a file.
        - Updates samples with an `id`.
        - Creates new samples without an `id`.
        - Deletes samples not present in the incoming data.
        - Ensures there is at least one sample.
        """
        if is_update:
            # Keep track of incoming sample IDs
            incoming_sample_ids = [s_data.get("id") for s_data in samples_data if "id" in s_data]

            # Delete samples not in the incoming data
            file_obj.sample.exclude(id__in=incoming_sample_ids).delete()

            # Update or create samples
            for s_data in samples_data:
                sample_id = s_data.get("id")
                if sample_id:
                    # Update existing sample
                    try:
                        sample_instance = file_obj.sample.get(id=sample_id)
                        sample_serializer = SampleSerializer(instance=sample_instance, data=s_data, context=self.context)
                        sample_serializer.is_valid(raise_exception=True)
                        sample_serializer.save()
                    except Sample.DoesNotExist:
                        raise serializers.ValidationError({"sample": f"Sample with id={sample_id} does not exist."})
                else:
                    # Create new sample
                    sample_serializer = SampleSerializer(data=s_data, context=self.context)
                    sample_serializer.is_valid(raise_exception=True)
                    sample_obj = sample_serializer.save()
                    file_obj.sample.add(sample_obj)
        else:
            # Create samples for a new file
            for s_data in samples_data:
                sample_serializer = SampleSerializer(data=s_data, context=self.context)
                sample_serializer.is_valid(raise_exception=True)
                sample_obj = sample_serializer.save()
                file_obj.sample.add(sample_obj)

        # Validation: Ensure at least one sample exists
        if file_obj.sample.count() == 0:
            raise serializers.ValidationError({"sample": "At least one sample is required."})