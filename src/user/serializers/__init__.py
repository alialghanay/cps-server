from .otp import OTPRequestSerializer, OTPVerifySerializer
from .employee import EmployeeSerializer
from .doctor import DoctorSerializer
from .patient import PatientSerializer
from .reset_password import ResetPasswordSerializer

__all__ = [

    # Users
    'EmployeeSerializer',
    'DoctorSerializer',
    'PatientSerializer',

    # OTP
    'OTPRequestSerializer',
    'OTPVerifySerializer',

    # Reset Password
    'ResetPasswordSerializer',
    ]