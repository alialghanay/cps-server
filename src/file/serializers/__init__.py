from rest_framework import serializers
from models import File, ClinicData, Diagnosis, Sample, User
from .clinic_data import ClinicDataSerializer
from .diagnosis import DiagnosisSerializer
from .sample import SampleSerializer

class FileSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True) 
    patient = serializers.StringRelatedField(read_only=True)
    clinic_data = ClinicDataSerializer()
    diagnosis = DiagnosisSerializer()
    sample = SampleSerializer(many=True)

    class Meta:
        model = File
        fields = '__all__'

    def create(self, validated_data):
        clinic_data_data = validated_data.pop('clinic_data')
        diagnosis_data = validated_data.pop('diagnosis')
        sample_data = validated_data.pop('sample')

        # Create related objects
        clinic_data = ClinicData.objects.create(**clinic_data_data)
        diagnosis = Diagnosis.objects.create(**diagnosis_data)

        file = File.objects.create(
            clinic_data=clinic_data,
            diagnosis=diagnosis,
            **validated_data
        )

        # Handle many-to-many field
        for sample in sample_data:
            file.sample.add(Sample.objects.create(**sample))
        
        return file