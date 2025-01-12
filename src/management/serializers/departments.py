from rest_framework import serializers
from management.models import Department

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'

class DepartmentNamesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ('id', 'name')