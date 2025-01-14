from .otp import OTPRequestSerializer, OTPVerifySerializer
from .employee import EmployeeSerializer, EmployeeNamesSerializer
from .doctor import DoctorSerializer, DoctorNamesSerializer
from .patient import PatientSerializer
from .reset_password import ResetPasswordSerializer

__all__ = [

    # Users
    'EmployeeSerializer',
    'EmployeeNamesSerializer',
    'DoctorSerializer',
    'DoctorNamesSerializer',
    'PatientSerializer',

    # OTP
    'OTPRequestSerializer',
    'OTPVerifySerializer',

    # Reset Password
    'ResetPasswordSerializer',
    ]