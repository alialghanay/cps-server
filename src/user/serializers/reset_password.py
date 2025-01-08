from rest_framework import serializers
from rest_framework.response import Response
from django.contrib.auth.hashers import make_password
from django.core.mail import send_mail
from user.models import OTP, Admin, Doctor, Patient, Reception
from django.contrib.contenttypes.models import ContentType
import uuid
from core.adapter import camel_to_snake, snake_to_camel

class ResetPasswordSerializer(serializers.Serializer):
    """Serializer for resetting password using OTP and token in a step-by-step process."""

    email = serializers.EmailField(required=False)
    username = serializers.CharField(required=False)
    user_type = serializers.ChoiceField(choices=['admin', 'doctor', 'patient', 'reception'], required=False)
    otp_code = serializers.CharField(required=False)
    new_password = serializers.CharField(write_only=True, required=False)
    repeat_password = serializers.CharField(write_only=True, required=False)
    token = serializers.UUIDField(required=False)

    def validate(self, data):
        step = self.context.get("step")
        if step == '1':  # Step 1: Request OTP
            required_fields = ['email', 'username', 'user_type']
            for field in required_fields:
                if not data.get(field):
                    raise serializers.ValidationError({field: f"{field} is required for step {step}."})

            user_model = {
                'admin': Admin,
                'doctor': Doctor,
                'patient': Patient,
                'reception': Reception,
            }.get(data['user_type'])

            try:
                user = user_model.objects.get(email=data['email'], username=data['username'])
            except user_model.DoesNotExist:
                raise serializers.ValidationError({"error": "User not found."})

            data['user'] = user  # Attach the user instance for later use

        elif step == '2':  # Step 2: Verify OTP
            required_fields = ['email', 'username', 'user_type', 'otp_code']
            for field in required_fields:
                if not data.get(field):
                    raise serializers.ValidationError({field: f"{field} is required for step {step}."})

            user_model = {
                'admin': Admin,
                'doctor': Doctor,
                'patient': Patient,
                'reception': Reception,
            }.get(data['user_type'])

            try:
                user = user_model.objects.get(email=data['email'], username=data['username'])
            except user_model.DoesNotExist:
                raise serializers.ValidationError({"error": "User not found."})

            data['user'] = user  # Attach the user instance for later use

        elif step == '3':  # Step 3: Reset Password
            required_fields = ['token', 'new_password', 'repeat_password']
            for field in required_fields:
                if not data.get(field):
                    raise serializers.ValidationError({field: f"{field} is required for step {step}."})

        return data

    def request_otp(self):
        """Generate and send OTP."""
        user = self.validated_data.get('user')  # Ensure user is available
        if not user:
            raise serializers.ValidationError({"error": "User information is missing."})

        otp_code = OTP.generate_otp()
        token = uuid.uuid4()

        # Create OTP entry but do not include the token in the email body
        otp = OTP.objects.create(
            content_type=ContentType.objects.get_for_model(user),
            object_id=user.id,
            otp_code=otp_code,
            token=token
        )

        # Send OTP to user's email
        send_mail(
            'Your OTP Code',
            f'Your OTP code is {otp_code}.',
            'no-reply@example.com',
            [user.email],
        )

        return {"detail": "OTP sent to your email. Proceed to verify OTP."}

    def verify_otp(self):
        """Verify OTP and return the token if valid."""
        user = self.validated_data.get('user')  # Ensure user is available
        otp_code = self.validated_data.get('otp_code')
        otp = OTP.objects.filter(
            content_type=ContentType.objects.get_for_model(user),
            object_id=user.id,
            otp_code=otp_code,
            is_used=False
        ).first()

        if otp and otp.is_valid():
            otp.is_used = True  # Mark the OTP as used
            otp.save()
            return {"detail": "OTP verified successfully. You can now reset your password.", "token": otp.token}

        raise serializers.ValidationError({"error": "Invalid or expired OTP."})

    def reset_password(self):
        """Reset password."""
        new_password = self.validated_data.get('new_password')
        repeat_password = self.validated_data.get('repeat_password')
        token = self.validated_data.get('token')

        if new_password != repeat_password:
            raise serializers.ValidationError({"error": "Passwords do not match."})

        otp = OTP.objects.filter(
            token=token,
            is_used=True
        ).first()

        if otp and otp.is_token_valid():
            user = otp.user  # Get the user from the OTP entry
            user.password = make_password(new_password)
            user.save()
            return {"detail": "Password reset successfully."}

        raise serializers.ValidationError({"error": "Invalid or expired OTP/token."})
    # Convert field names from snake_case to camelCase when sending data to the frontend
    def to_representation(self, instance):
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    # Convert field names from camelCase to snake_case when accepting data from the frontend
    def to_internal_value(self, data):
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)