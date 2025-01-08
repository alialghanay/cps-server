from .otp import OTPRequestSerializer, OTPVerifySerializer
from .admin import AdminSerializer
from .doctor import DoctorSerializer
from .reception import ReceptionSerializer
from .patient import PatientSerializer
from .reset_password import ResetPasswordSerializer
from .staff import StaffSerializer

__all__ = [

    # Users
    'AdminSerializer',
    'DoctorSerializer',
    'ReceptionSerializer',
    'PatientSerializer',
    'StaffSerializer',

    # OTP
    'OTPRequestSerializer',
    'OTPVerifySerializer',

    # Reset Password
    'ResetPasswordSerializer',
    ]