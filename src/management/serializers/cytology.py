from rest_framework import serializers
from management.models import Cytology

class CytologySerializer(serializers.ModelSerializer):
    class Meta:
        model = Cytology
        fields = '__all__'

class CytologyNamesSerializer(serializers.ModelSerializer):
    ''' Serializer for Cytology names '''
    name = serializers.SerializerMethodField()

    def get_name(self, obj):
        return f"{obj.name} - {obj.system.name}"
    
    class Meta:
        model = Cytology
        fields = ('id', 'name')