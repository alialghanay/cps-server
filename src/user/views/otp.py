from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.core.mail import send_mail
from user.models import OTP, Admin, Doctor, Patient, Reception
from user.serializers import OTPRequestSerializer, OTPVerifySerializer
from django.contrib.contenttypes.models import ContentType


class SendOTPView(APIView):
    def post(self, request, *args, **kwargs):
        serializer = OTPRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user_type = serializer.validated_data['user_type']
        email = serializer.validated_data['email']

        user_model = {
            'admin': Admin,
            'doctor': Doctor,
            'patient': Patient,
            'reception': Reception,
        }.get(user_type)
        user = user_model.objects.get(email=email)

        otp_code = OTP.generate_otp()
        OTP.objects.create(
            content_type=ContentType.objects.get_for_model(user),
            object_id=user.id,
            otp_code=otp_code
        )

        send_mail(
            'Your OTP Code',
            f'Your OTP code is {otp_code}',
            'no-reply@example.com',
            [email],
        )

        return Response({"detail": "OTP sent to your email."}, status=status.HTTP_200_OK)

class VerifyOTPView(APIView):
    def post(self, request, *args, **kwargs):
        serializer = OTPVerifySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # Mark OTP as used
        user_type = serializer.validated_data['user_type']
        email = serializer.validated_data['email']
        otp_code = serializer.validated_data['otp_code']

        user_model = {
            'admin': Admin,
            'doctor': Doctor,
            'patient': Patient,
            'reception': Reception,
        }.get(user_type)
        user = user_model.objects.get(email=email)

        otp = OTP.objects.filter(
            content_type=ContentType.objects.get_for_model(user),
            object_id=user.id,
            otp_code=otp_code,
            is_used=False
        ).first()

        if otp and otp.is_valid():
            otp.is_used = True
            otp.save()
            return Response({"detail": "OTP verified successfully."}, status=status.HTTP_200_OK)

        return Response({"detail": "Invalid or expired OTP."}, status=status.HTTP_400_BAD_REQUEST)