from rest_framework import serializers
from django.contrib.contenttypes.models import ContentType
from user.models import OTP, Admin, Doctor, Patient, Reception
from core.adapter import camel_to_snake, snake_to_camel

class OTPRequestSerializer(serializers.Serializer):
    ''' Serializer for OTP request '''
    email = serializers.EmailField()
    user_type = serializers.ChoiceField(choices=[
        ('admin', 'Admin'),
        ('doctor', 'Doctor'),
        ('patient', 'Patient'),
        ('reception', 'Reception'),
    ])

    def validate(self, data):
        user_model = {
            'admin': Admin,
            'doctor': Doctor,
            'patient': Patient,
            'reception': Reception,
        }.get(data['user_type'])

        if not user_model.objects.filter(email=data['email']).exists():
            raise serializers.ValidationError("Email not registered.")
        return data
     # Convert field names from snake_case to camelCase when sending data to the frontend
    def to_representation(self, instance):
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    # Convert field names from camelCase to snake_case when accepting data from the frontend
    def to_internal_value(self, data):
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)

class OTPVerifySerializer(serializers.Serializer):
    ''' Serializer for OTP verification '''
    email = serializers.EmailField()
    otp_code = serializers.CharField(max_length=6)
    user_type = serializers.ChoiceField(choices=[
        ('admin', 'Admin'),
        ('doctor', 'Doctor'),
        ('patient', 'Patient'),
        ('reception', 'Reception'),
    ])

    def validate(self, data):
        user_model = {
            'admin': Admin,
            'doctor': Doctor,
            'patient': Patient,
            'reception': Reception,
        }.get(data['user_type'])

        try:
            user = user_model.objects.get(email=data['email'])
            otp = OTP.objects.filter(
                content_type=ContentType.objects.get_for_model(user),
                object_id=user.id,
                otp_code=data['otp_code'],
                is_used=False
            ).first()
            if not otp or not otp.is_valid():
                raise serializers.ValidationError("Invalid or expired OTP.")
            return data
        except user_model.DoesNotExist:
            raise serializers.ValidationError("Invalid email or OTP.")
    # Convert field names from snake_case to camelCase when sending data to the frontend
    def to_representation(self, instance):
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    # Convert field names from camelCase to snake_case when accepting data from the frontend
    def to_internal_value(self, data):
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)