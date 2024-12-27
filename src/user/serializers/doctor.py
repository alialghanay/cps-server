from rest_framework import serializers
from user.models import Doctor

class DoctorSerializer(serializers.ModelSerializer):
    ''' Serializer for Doctor model '''
    name = serializers.SerializerMethodField()

    class Meta:
        model = Doctor
        fields = [
            'id',
            'username',
            'name',
            'email',
            'phone_number',
            'address',
            'role',
            'is_active',
        ]
        
    def get_name(self, obj):
        """Concatenate first_name and last_name to create full_name."""
        return f"{obj.first_name} {obj.middle_name} {obj.last_name}"