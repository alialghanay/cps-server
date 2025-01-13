# Views for user roles
from .employee import EmployeeViewSet
from .doctor import DoctorViewSet
from .patient import PatientViewSet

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
    'EmployeeViewSet', 
    'DoctorViewSet', 
    'PatientViewSet',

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