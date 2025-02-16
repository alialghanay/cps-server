from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from user.serializers import ResetPasswordSerializer
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from rest_framework.permissions import AllowAny


@method_decorator(csrf_exempt, name='dispatch')
class ResetPasswordView(APIView):
    """
    API View for resetting password using OTP and token in a step-by-step process.
    """

    permission_classes = (AllowAny,)

    def post(self, request, *args, **kwargs):
        step = request.data.get("step")  # Extract the step from the request
        if not step:
            return Response({"error": "الخطوة مطلوبة."}, status=status.HTTP_400_BAD_REQUEST)

        serializer = ResetPasswordSerializer(data=request.data, context={"step": step})

        if step == '1':
            # Step 1: Request OTP
            if serializer.is_valid():
                result = serializer.request_otp()
                return Response(result, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        elif step == '2':
            # Step 2: Verify OTP
            if serializer.is_valid():
                result = serializer.verify_otp()
                return Response(result, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        elif step == '3':
            # Step 3: Reset Password
            if serializer.is_valid():
                result = serializer.reset_password()
                return Response(result, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response({"error": "الخطوة المقدمة غير صالحة."}, status=status.HTTP_400_BAD_REQUEST)