from django.contrib.auth import get_user_model
from django.test import TestCase
from user.models import Employee, Doctor, Patient, OTP
from management.models import City, National
from django.contrib.contenttypes.models import ContentType
from django.utils.timezone import now

User = get_user_model()

class EmployeeModelTest(TestCase):
    """Test case for the Employee model."""
    
    def setUp(self):
        self.admin_user = Employee.objects.create_user(
            username="admin_user",
            email="admin@example.com",
            password="adminpassword",
            role="admin",
            first_name="Admin",
            last_name="User"
        )
        
        self.reception_user = Employee.objects.create_user(
            username="reception_user",
            email="reception@example.com",
            password="receptionpassword",
            role="reception",
            first_name="Reception",
            last_name="User"
        )
        
        self.data_entry_user = Employee.objects.create_user(
            username="data_entry_user",
            email="dataentry@example.com",
            password="dataentrypassword",
            role="data_entry",
            first_name="Data",
            last_name="Entry"
        )
    
    def test_employee_roles(self):
        """Ensure employees have the correct roles."""
        self.assertEqual(self.admin_user.role, "admin")
        self.assertEqual(self.reception_user.role, "reception")
        self.assertEqual(self.data_entry_user.role, "data_entry")
    
    def test_has_permission(self):
        """Test the has_permission method for different roles."""
        self.assertTrue(self.admin_user.has_permission("delete_user"))
        self.assertTrue(self.reception_user.has_permission("create_patient"))
        self.assertFalse(self.reception_user.has_permission("delete_user"))
        self.assertTrue(self.data_entry_user.has_permission("enter_data"))
        self.assertFalse(self.data_entry_user.has_permission("create_patient"))

class DoctorModelTest(TestCase):
    """Test case for the Doctor model."""
    
    def setUp(self):
        self.sho_doctor = Doctor.objects.create_user(
            username="sho_user",
            email="sho@example.com",
            password="shopassword",
            role="sho",
            first_name="Sho",
            last_name="Doctor"
        )
        
        self.specialist_doctor = Doctor.objects.create_user(
            username="specialist_user",
            email="specialist@example.com",
            password="specialistpassword",
            role="specialist",
            first_name="Specialist",
            last_name="Doctor"
        )
        
        self.consultant_doctor = Doctor.objects.create_user(
            username="consultant_user",
            email="consultant@example.com",
            password="consultantpassword",
            role="consultant",
            first_name="Consultant",
            last_name="Doctor"
        )
    
    def test_doctor_roles(self):
        """Ensure doctors have the correct roles."""
        self.assertEqual(self.sho_doctor.role, "sho")
        self.assertEqual(self.specialist_doctor.role, "specialist")
        self.assertEqual(self.consultant_doctor.role, "consultant")
    
    def test_doctor_permissions(self):
        """Test permissions for different doctor roles."""
        self.assertTrue(self.sho_doctor.can_write_report())
        self.assertFalse(self.sho_doctor.can_approve_report())
        self.assertTrue(self.specialist_doctor.can_approve_report())
        self.assertTrue(self.consultant_doctor.can_approve_report())

class PatientModelTest(TestCase):
    """Test case for the Patient model."""
    
    def setUp(self):
        self.nationality = National.objects.create(name="ليبي")
        self.city = City.objects.create(name="طرابلس", country=self.nationality)
        self.residence = City.objects.create(name="بنغازي", country=self.nationality)
        
        self.patient = Patient.objects.create_user(
            username="patient_user",
            email="patient@example.com",
            password="patientpassword",
            first_name="John",
            middle_name="A",
            last_name="Doe",
            gender="male",
            id_or_passport="12345678901",
            nationality=self.nationality,
            city=self.city,
            residence=self.residence,
            phone_number="0912345678"
        )
    
    def test_patient_creation(self):
        """Ensure the patient model saves correctly."""
        self.assertEqual(self.patient.first_name, "John")
        self.assertEqual(self.patient.middle_name, "A")
        self.assertEqual(self.patient.last_name, "Doe")
        self.assertEqual(self.patient.gender, "male")
        self.assertEqual(self.patient.id_or_passport, "12345678901")
        self.assertEqual(self.patient.nationality.name, "ليبي")
        self.assertEqual(self.patient.city.name, "طرابلس")
        self.assertEqual(self.patient.residence.name, "بنغازي")
    
    def test_patient_permissions(self):
        """Test patient permission methods."""
        self.assertTrue(self.patient.can_view_report())

class OTPModelTest(TestCase):
    """Test case for the OTP model."""

    def setUp(self):
        """Set up test user and OTP instance."""
        # Create a user (Employee) instance
        self.user = Employee.objects.create(
            username="test_user",
            email="test@example.com",
            password="password123",
            role="admin"
        )

        # Get content type for GenericForeignKey
        self.content_type = ContentType.objects.get_for_model(Employee)

        # Create an OTP for the user
        self.otp = OTP.objects.create(
            content_type=self.content_type,
            object_id=self.user.id,
            user=self.user,
            otp_code=OTP.generate_otp(),
        )

    def test_generate_otp(self):
        """Ensure OTP is generated correctly."""
        otp_code = OTP.generate_otp()
        self.assertEqual(len(otp_code), 6)
        self.assertTrue(otp_code.isdigit())

    def test_otp_validity(self):
        """Check OTP validity within the allowed timeframe."""
        self.assertTrue(self.otp.is_valid())  # OTP should be valid immediately after creation

    def test_expired_otp(self):
        """Ensure OTP becomes invalid after expiration."""
        self.otp.created_at = now() - OTP.EXPIRATION_TIME  # Simulate expired OTP
        self.otp.save()
        self.assertFalse(self.otp.is_valid())

    def test_token_validity(self):
        """Ensure the token remains valid within the expiration time."""
        self.assertTrue(self.otp.is_token_valid())

    def test_token_invalid_after_expiration(self):
        """Ensure token becomes invalid after expiration."""
        self.otp.created_at = now() - OTP.EXPIRATION_TIME
        self.otp.save()
        self.assertFalse(self.otp.is_token_valid())

    def test_use_otp(self):
        """Ensure an OTP can be used and marked as used."""
        self.otp.is_used = True
        self.otp.save()
        self.assertFalse(self.otp.is_valid())  # Used OTP should be invalid

    def test_unique_token(self):
        """Ensure each OTP has a unique token."""
        otp2 = OTP.objects.create(
            content_type=self.content_type,
            object_id=self.user.id,
            user=self.user,
            otp_code=OTP.generate_otp(),
        )
        self.assertNotEqual(self.otp.token, otp2.token)  # Tokens should be unique