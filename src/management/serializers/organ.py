from rest_framework import serializers
from management.models import Organ, SubOrgan

class OrganSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organ
        fields = '__all__'

class SubOrganSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubOrgan
        fields = '__all__'