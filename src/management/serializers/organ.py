from rest_framework import serializers
from management.models import Organ, SubOrgan

class OrganSerializer(serializers.ModelSerializer):
    ''' Serializer for Organ '''
    class Meta:
        model = Organ
        fields = '__all__'

class SubOrganSerializer(serializers.ModelSerializer):
    ''' Serializer for SubOrgan '''
    class Meta:
        model = SubOrgan
        fields = '__all__'

class SubOrganNamesSerializer(serializers.ModelSerializer):
    ''' Serializer for SubOrgan names '''
    name = serializers.SerializerMethodField()

    def get_name(self, obj):
        return f"{obj.name} - {obj.organ.name}"
    
    class Meta:
        model = SubOrgan
        fields = ('id', 'name')