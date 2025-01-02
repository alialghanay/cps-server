from rest_framework.views import APIView
from rest_framework.parsers import FormParser
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import status
from rest_framework.permissions import AllowAny
from django.contrib.auth import authenticate

class TokenRefreshFormView(APIView):
    permission_classes = (AllowAny,)
    parser_classes = [FormParser]

    def post(self, request, *args, **kwargs):
        refresh_token = request.data.get('refresh')

        if not refresh_token:
            return Response({'detail': 'Refresh token is required.'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            refresh = RefreshToken(refresh_token)
            access_token = refresh.access_token
            return Response({
                'access': str(access_token)
            })
        except Exception as e:
            return Response({'detail': 'Invalid refresh token.'}, status=status.HTTP_401_UNAUTHORIZED)
        

class TokenObtainPairFormView(APIView):
    permission_classes = (AllowAny,)
    parser_classes = [FormParser]

    def post(self, request, *args, **kwargs):
        username = request.data.get('username')
        password = request.data.get('password')

        if not username or not password:
            return Response({'detail': 'Username and password are required.'}, status=status.HTTP_400_BAD_REQUEST)

        user = authenticate(username=username, password=password)

        if user is None:
            return Response({'detail': 'Invalid credentials.'}, status=status.HTTP_401_UNAUTHORIZED)
        
         # Determine user type
        if user.is_admin():
            user_type = 'admin'
        elif user.is_doctor():
            user_type = 'doctor'
        elif user.is_patient():
            user_type = 'patient'
        elif user.is_reception():
            user_type = 'reception'
        else:
            user_type = 'unknown'
        if user is not None:
            refresh = RefreshToken.for_user(user)
            return Response({
                'name' : user.get_full_name(),
                'username': user.username,
                'user_type' : user_type,
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            })
        return Response({'detail': 'Invalid credentials.'}, status=status.HTTP_401_UNAUTHORIZED)