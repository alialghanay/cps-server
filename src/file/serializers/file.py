from rest_framework import serializers
from file.models import File, ClinicData, Diagnosis, Sample
from user.serializers import PatientSerializer
from file.serializers import ClinicDataSerializer, DiagnosisSerializer, SampleSerializer
from django.contrib.contenttypes.models import ContentType
from user.models import Employee, Doctor
from core.adapter import camel_to_snake, snake_to_camel


class FileSerializer(serializers.ModelSerializer):
    created_by = serializers.SerializerMethodField()
    updated_by = serializers.SerializerMethodField()
    patient = PatientSerializer(required=True)
    clinic_data = ClinicDataSerializer(required=True)
    diagnosis = DiagnosisSerializer(allow_null=True, required=False)
    sample = SampleSerializer(many=True)

    class Meta:
        model = File
        exclude = ["content_type", "object_id"]

    def get_created_by(self, obj):
        return self._get_user_info(obj.created_by)

    def get_updated_by(self, obj):
        return self._get_user_info(obj.updated_by)

    def _get_user_info(self, user):
        if not user:
            return None
        return {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "role": "Employee" if isinstance(user, Employee) else "Doctor" if isinstance(user, Doctor) else "Unknown",
        }

    def _process_related_fields(self, validated_data):
        patient_data = validated_data.pop("patient", None)
        if not patient_data:
            raise serializers.ValidationError("Patient data is required.")
        
        clinic_data_data = validated_data.pop("clinic_data")
        diagnosis_data = validated_data.pop("diagnosis", None)
        sample_data = validated_data.pop("sample", [])

        patient_data = self._convert_related_ids(patient_data, ["nationality", "city", "residence"])
        patient_serializer = PatientSerializer(data=patient_data, context=self.context)
        patient_serializer.is_valid(raise_exception=True)
        patient = patient_serializer.save()

        clinic_data = ClinicData.objects.create(**clinic_data_data)
        diagnosis = Diagnosis.objects.create(**diagnosis_data) if diagnosis_data else None
        samples = [Sample.objects.create(**data) for data in sample_data]
        return patient, clinic_data, diagnosis, samples

    def get_patient(self, obj):
        patient_serializer = PatientSerializer(obj.patient, context=self.context)
        patient_data = patient_serializer.data

        if self.context.get("request") and self.context["request"].method == "POST" and "password" in self.context:
            patient_data["password"] = self.context["password"]

        return patient_data

    @staticmethod
    def _convert_related_ids(data, fields):
        for field in fields:
            if field in data:
                data[field] = data[field].id
        return data

    def create(self, validated_data):
        patient, clinic_data, diagnosis, samples = self._process_related_fields(validated_data)
        user = self.context["request"].user
        content_type = ContentType.objects.get_for_model(Employee if user.is_employee() else Doctor)
        validated_data.update({"content_type": content_type, "object_id": user.id, "updated_by": user})

        file = File.objects.create(
            patient=patient, clinic_data=clinic_data, diagnosis=diagnosis, **validated_data
        )
        file.sample.set(samples)
        return file

    def update(self, instance, validated_data):
        if "patient" in validated_data:
            patient_data = validated_data.pop("patient")
            patient_data = self._convert_related_ids(patient_data, ["nationality", "city", "residence"])
            patient_serializer = PatientSerializer(instance=instance.patient, data=patient_data, context=self.context)
            patient_serializer.is_valid(raise_exception=True)
            patient_serializer.save()

        if "clinic_data" in validated_data:
            clinic_data_data = validated_data.pop("clinic_data")
            for attr, value in clinic_data_data.items():
                setattr(instance.clinic_data, attr, value)
            instance.clinic_data.save()

        if "diagnosis" in validated_data and instance.diagnosis:
            diagnosis_data = validated_data.pop("diagnosis")
            for attr, value in diagnosis_data.items():
                setattr(instance.diagnosis, attr, value)
            instance.diagnosis.save()

        if "sample" in validated_data:
            sample_data = validated_data.pop("sample")
            samples = [Sample.objects.create(**data) for data in sample_data]
            instance.sample.set(samples)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.updated_by = self.context["request"].user
        instance.save()
        return instance

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data["patient"] = self.get_patient(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    def to_internal_value(self, data):
        return super().to_internal_value({camel_to_snake(k): v for k, v in data.items()})