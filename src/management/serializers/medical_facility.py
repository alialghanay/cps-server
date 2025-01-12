from rest_framework import serializers
from management.models import MedicalFacility

class MedicalFacilitySerializer(serializers.ModelSerializer):
    ''' Serializer for MedicalFacility model that returns all fields '''
    class Meta:
        model = MedicalFacility
        fields = '__all__'

class MedicalFacilityNameSerializer(serializers.ModelSerializer):
    ''' Serializer for MedicalFacility model that returns only the id and name '''
    name = serializers.SerializerMethodField()
    
    def get_name(self, obj):
        return f'{obj.name} - {obj.type}'
    
    class Meta:
        model = MedicalFacility
        fields = ['id', 'name']