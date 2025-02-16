from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from user.models import Employee, Doctor, Patient, OTP
from management.models import City, National
from user.serializers import EmployeeSerializer, DoctorSerializer, PatientSerializer, OTPRequestSerializer, OTPVerifySerializer
from django.contrib.contenttypes.models import ContentType
from django.utils.timezone import now

User = get_user_model()

# The Employee, Doctor, and Patient serializers are tested in this file.
# The Employee serializer is tested for serialization.
# The Doctor serializer is tested for serialization.
# The Patient serializer is tested for serialization.


class EmployeeSerializerTest(APITestCase):
    """Test case for the Employee serializer."""
    
    def setUp(self):
        self.employee = Employee.objects.create(
            username="test_user",
            email="test@example.com",
            first_name="Test",
            last_name="User",
            role="admin",
        )
    
    def test_employee_serializer(self):
        """Ensure the serializer correctly serializes employee data."""
        serializer = EmployeeSerializer(instance=self.employee)
        data = serializer.data
        
        self.assertEqual(data["username"], "test_user")
        self.assertEqual(data["email"], "test@example.com")
        self.assertEqual(data["name"], "Test User")
        self.assertEqual(data["role"], "admin")

class DoctorSerializerTest(APITestCase):
    """Test case for the Doctor serializer."""
    
    def setUp(self):
        self.doctor = Doctor.objects.create(
            username="test_doctor",
            email="testdoctor@example.com",
            first_name="Test",
            middle_name="M",
            last_name="Doctor",
            role="consultant",
        )
    
    def test_doctor_serializer(self):
        """Ensure the serializer correctly serializes doctor data."""
        serializer = DoctorSerializer(instance=self.doctor)
        data = serializer.data
        
        self.assertEqual(data["username"], "test_doctor")
        self.assertEqual(data["email"], "testdoctor@example.com")
        self.assertEqual(data["name"], "Test M Doctor")
        self.assertEqual(data["role"], "consultant")

class PatientSerializerTest(APITestCase):
    """Test case for the Patient serializer."""
    
    def setUp(self):
        self.nationality = National.objects.create(name="ليبي")
        self.city = City.objects.create(name="طرابلس", country=self.nationality)
        self.residence = City.objects.create(name="بنغازي", country=self.nationality)
        
        self.patient = Patient.objects.create(
            email="testpatient@example.com",
            first_name="Jane",
            middle_name="B",
            last_name="Doe",
            gender="female",
            id_or_passport="98765432101",
            nationality=self.nationality,
            city=self.city,
            residence=self.residence,
            phone_number="0923456789"
        )
    
    def test_patient_serializer(self):
        """Ensure the serializer correctly serializes patient data."""
        serializer = PatientSerializer(instance=self.patient)
        data = serializer.data
        self.assertEqual(data["phoneNumber"], "0923456789")
        self.assertEqual(data["email"], "testpatient@example.com")
        self.assertEqual(data["name"], "Jane B Doe")
        self.assertEqual(data["gender"], "female")

class OTPSerializerTest(APITestCase):
    """Test case for OTP serializers (request and verification)."""

    def setUp(self):
        """Set up test users and OTPs."""
        self.employee = Employee.objects.create(
            username="test_employee",
            email="employee@example.com",
            password="password123",
            role="admin"
        )
        self.doctor = Doctor.objects.create(
            username="test_doctor",
            email="doctor@example.com",
            password="password123",
            role="specialist"
        )
        self.patient = Patient.objects.create(
            username="test_patient",
            email="patient@example.com",
            password="password123"
        )

        # Generate OTP for the employee
        self.otp = OTP.objects.create(
            content_type=ContentType.objects.get_for_model(Employee),
            object_id=self.employee.id,
            otp_code=OTP.generate_otp(),
        )

    ### **Tests for `OTPRequestSerializer`**
    def test_valid_employee_otp_request(self):
        """Ensure OTP request serializer validates registered emails."""
        data = {"email": "employee@example.com", "user_type": "employee"}
        serializer = OTPRequestSerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_invalid_email_otp_request(self):
        """Ensure OTP request fails for unregistered email."""
        data = {"email": "invalid@example.com", "user_type": "employee"}
        serializer = OTPRequestSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("Email not registered.", serializer.errors["non_field_errors"])

    def test_invalid_user_type_otp_request(self):
        """Ensure OTP request fails for incorrect user type."""
        data = {"email": "employee@example.com", "user_type": "invalid_type"}
        serializer = OTPRequestSerializer(data=data)
        self.assertFalse(serializer.is_valid())

    ### **Tests for `OTPVerifySerializer`**
    def test_valid_otp_verification(self):
        """Ensure OTP verification works for a valid OTP."""
        data = {
            "email": "employee@example.com",
            "otp_code": self.otp.otp_code,
            "user_type": "employee",
        }
        serializer = OTPVerifySerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_invalid_otp_verification(self):
        """Ensure OTP verification fails for an invalid OTP."""
        data = {
            "email": "employee@example.com",
            "otp_code": "000000",  # Fake OTP
            "user_type": "employee",
        }
        serializer = OTPVerifySerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("Invalid or expired OTP.", serializer.errors["non_field_errors"])

    def test_expired_otp_verification(self):
        """Ensure OTP verification fails for an expired OTP."""
        self.otp.created_at = now() - OTP.EXPIRATION_TIME  # Expire OTP
        self.otp.save()

        data = {
            "email": "employee@example.com",
            "otp_code": self.otp.otp_code,
            "user_type": "employee",
        }
        serializer = OTPVerifySerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("Invalid or expired OTP.", serializer.errors["non_field_errors"])

    def test_invalid_user_type_verification(self):
        """Ensure OTP verification fails for incorrect user type."""
        data = {
            "email": "employee@example.com",
            "otp_code": self.otp.otp_code,
            "user_type": "doctor",  # Wrong user type
        }
        serializer = OTPVerifySerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("Invalid email or OTP.", serializer.errors["non_field_errors"])
