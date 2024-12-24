from .otp import OTPRequestSerializer, OTPVerifySerializer
from .admin import AdminSerializer
from .doctor import DoctorSerializer
from .reception import ReceptionSerializer
from .patient import PatientSerializer

__all__ = ['AdminSerializer', 'DoctorSerializer', 'ReceptionSerializer', 'PatientSerializer', 'OTPRequestSerializer', 'OTPVerifySerializer']