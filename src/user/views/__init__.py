# Views for user roles
from .admin import AdminViewSet
from .reception import ReceptionViewSet
from .doctor import DoctorViewSet
from .patient import PatientViewSet
from .staff import StaffListView

# Views for OTP operations
from .otp import SendOTPView, VerifyOTPView

# Views for token operations
from .token_form import TokenObtainPairFormView, TokenRefreshFormView

# Miscellaneous views
from .toggle_user_status import ToggleUserStatusView
from .reset_password import ResetPasswordView

# Define __all__ for explicit exports
__all__ = [
    # User role viewsets
    'AdminViewSet', 
    'ReceptionViewSet', 
    'DoctorViewSet', 
    'PatientViewSet',
    'StaffListView',

    # OTP views
    'SendOTPView', 
    'VerifyOTPView',

    # Token views
    'TokenObtainPairFormView', 
    'TokenRefreshFormView',

    # Miscellaneous
    'ToggleUserStatusView',
    'ResetPasswordView',
]