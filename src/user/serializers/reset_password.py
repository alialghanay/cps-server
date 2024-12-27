from rest_framework import serializers
from rest_framework.response import Response
from django.contrib.auth.hashers import make_password
from django.core.mail import send_mail
from user.models import OTP, Admin, Doctor, Patient, Reception
from django.contrib.contenttypes.models import ContentType
import uuid

class ResetPasswordSerializer(serializers.Serializer):
    """Serializer for resetting password using OTP and token in a step-by-step process."""

    email = serializers.EmailField()
    username = serializers.CharField()
    user_type = serializers.ChoiceField(choices=['admin', 'doctor', 'patient', 'reception'])
    otp_code = serializers.CharField(required=False)
    new_password = serializers.CharField(write_only=True, required=False)
    repeat_password = serializers.CharField(write_only=True, required=False)
    token = serializers.UUIDField(required=False)

    def validate(self, data):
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
        return data

    def request_otp(self):
        """Generate and send OTP."""
        user = self.validated_data['user']
        otp_code = OTP.generate_otp()
        token = uuid.uuid4()

        # Create OTP entry but do not include the token in the email body
        otp = OTP.objects.create(
            content_type=ContentType.objects.get_for_model(user),
            object_id=user.id,
            otp_code=otp_code,
            token=token
        )

        # Send OTP to user's email, but without the token in the message
        send_mail(
            'Your OTP Code',
            f'Your OTP code is {otp_code}.',
            'no-reply@example.com',
            [user.email],
        )

        return {"detail": "OTP sent to your email. Proceed to verify OTP."}

    def verify_otp(self):
        """Verify OTP and return the token if valid."""
        user = self.validated_data['user']
        otp_code = self.validated_data['otp_code']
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
        user = self.validated_data['user']
        new_password = self.validated_data['new_password']
        repeat_password = self.validated_data['repeat_password']
        token = self.validated_data['token']

        if new_password != repeat_password:
            raise serializers.ValidationError({"error": "Passwords do not match."})

        otp = OTP.objects.filter(
            content_type=ContentType.objects.get_for_model(user),
            object_id=user.id,
            token=token,
            is_used=True
        ).first()

        if otp and otp.is_token_valid():
            user.password = make_password(new_password)
            user.save()
            return {"detail": "Password reset successfully."}

        raise serializers.ValidationError({"error": "Invalid or expired OTP/token."})