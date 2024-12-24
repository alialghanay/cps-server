from rest_framework import serializers
from management.models import Cytology

class CytologySerializer(serializers.ModelSerializer):
    class Meta:
        model = Cytology
        fields = '__all__'