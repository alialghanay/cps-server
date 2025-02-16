from rest_framework.views import APIView
from rest_framework.parsers import FormParser
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import status
from rest_framework.permissions import AllowAny
from django.contrib.auth import authenticate
from common.adapter import camel_to_snake, snake_to_camel


class TokenRefreshFormView(APIView):
    permission_classes = (AllowAny,)
    parser_classes = [FormParser]

    def post(self, request, *args, **kwargs):
        refresh_token = request.data.get('refresh')

        if not refresh_token:
            return Response({'detail': 'مطلوب رمز التحديث.'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            refresh = RefreshToken(refresh_token)
            access_token = refresh.access_token
            return Response({
                snake_to_camel('access'): str(access_token)
            })
        except Exception as e:
            return Response({'detail': 'رمز التحديث غير صالح.'}, status=status.HTTP_401_UNAUTHORIZED)
        

class TokenObtainPairFormView(APIView):
    permission_classes = (AllowAny,)
    parser_classes = [FormParser]

    def post(self, request, *args, **kwargs):
        username = request.data.get('username')
        password = request.data.get('password')

        if not username or not password:
            return Response({'detail': 'اسم المستخدم وكلمة المرور مطلوبان.'}, status=status.HTTP_400_BAD_REQUEST)

        user = authenticate(username=username, password=password)

        if user is None:
            return Response({'detail': 'اسم المستخدم او كلمة المرور غير صالحان'}, status=status.HTTP_401_UNAUTHORIZED)
        
        # Determine user type
        if hasattr(user, 'employee'):
            user_type = user.employee.role
        elif hasattr(user, 'doctor'):
            user_type = user.doctor.role
        elif hasattr(user, 'patient'):
            user_type = 'patient'
        else:
            user_type = 'unknown'

        refresh = RefreshToken.for_user(user)
        return Response({
            snake_to_camel('name'): user.get_full_name(),
            snake_to_camel('username'): user.username,
            snake_to_camel('user_type'): user_type,
            snake_to_camel('refresh'): str(refresh),
            snake_to_camel('access'): str(refresh.access_token),
        })