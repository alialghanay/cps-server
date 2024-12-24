from .admin import AdminViewSet
from .reception import ReceptionViewSet
from .doctor import DoctorViewSet
from .patient import PatientViewSet
from .otp import SendOTPView, VerifyOTPView
from .token_form_view import  TokenObtainPairFormView, TokenRefreshFormView

__all__ = ['AdminViewSet', 'ReceptionViewSet', 'DoctorViewSet', 'PatientViewSet', 'SendOTPView', 'VerifyOTPView', 'TokenObtainPairFormView', 'TokenRefreshFormView']

