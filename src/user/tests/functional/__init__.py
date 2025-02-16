from rest_framework.test import APITestCase
from rest_framework import status
from user.models import Doctor, Employee, Patient
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model

User = get_user_model()

class DoctorAPITestCase(APITestCase):
    """API test case for Doctor endpoints."""

    def setUp(self):
        """Create test users."""
        self.admin = Employee.objects.create_user(
            username="admin_user",
            email="admin@example.com",
            password="adminpassword",
            role="admin"
        )
        self.doctor = Doctor.objects.create_user(
            username="doctor1",
            email="doctor1@example.com",
            password="doctorpassword",
            role="sho"
        )
        self.token = RefreshToken.for_user(self.admin).access_token
        self.auth_headers = {"HTTP_AUTHORIZATION": f"Bearer {self.token}"}

    def test_list_doctors(self):
        """Test retrieving list of doctors."""
        response = self.client.get("/auth/api/doctors/", **self.auth_headers)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)

    def test_search_doctors(self):
        """Test searching doctors by name."""
        response = self.client.get("/auth/api/doctors/?search=doctor1", **self.auth_headers)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["results"][0]["username"], "doctor1")

    def test_create_doctor(self):
        """Test creating a new doctor."""
        data = {
            "username": "doctor2",
            "email": "doctor2@example.com",
            "password": "doctorpassword",
            "role": "specialist"
        }
        response = self.client.post("/auth/api/doctors/", data, **self.auth_headers)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["username"], "doctor2")

    def test_get_doctor_detail(self):
        """Test retrieving a single doctor."""
        response = self.client.get(f"/auth/api/doctors/{self.doctor.id}/", **self.auth_headers)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["username"], "doctor1")
    
    def test_update_doctor(self):
        """Test updating doctor info."""
        data = {"firstName": "Updated", "middleName": "m", "lastName": "Doctor"}  # Ensure correct format

        response = self.client.patch(f"/auth/api/doctors/{self.doctor.id}/", data, **self.auth_headers)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "Updated m Doctor")  # Check correct format

    def test_delete_doctor(self):
        """Test deleting a doctor."""
        response = self.client.delete(f"/auth/api/doctors/{self.doctor.id}/", **self.auth_headers)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)


class EmployeeAPITestCase(APITestCase):
    """API test case for Employee endpoints."""

    def setUp(self):
        self.admin = Employee.objects.create_user(
            username="admin_user",
            email="admin@example.com",
            password="adminpassword",
            role="admin"
        )
        self.employee = Employee.objects.create_user(
            username="employee1",
            email="employee1@example.com",
            password="employeepassword",
            role="data_entry"
        )
        self.token = RefreshToken.for_user(self.admin).access_token
        self.auth_headers = {"HTTP_AUTHORIZATION": f"Bearer {self.token}"}

    def test_list_employees(self):
        """Test retrieving list of employees."""
        response = self.client.get("/auth/api/employees/", **self.auth_headers)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data['results']), 1)

    def test_create_employee(self):
        """Test creating a new employee."""
        data = {
            "username": "employee2",
            "email": "employee2@example.com",
            "password": "employeepassword",
            "role": "reception"
        }
        response = self.client.post("/auth/api/employees/", data, **self.auth_headers)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["username"], "employee2")


class AuthenticationAPITestCase(APITestCase):
    """API test case for Authentication endpoints."""

    def setUp(self):
        self.user = Employee.objects.create_user(
            username="test_user",
            email="test@example.com",
            password="testpassword",
            role="admin"
        )

    def test_obtain_jwt_token(self):
        """Test obtaining JWT token."""
        data = "username=test_user&password=testpassword"
        response = self.client.post("/auth/login/", data, content_type="application/x-www-form-urlencoded")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)

    def test_refresh_jwt_token(self):
        """Test refreshing JWT token."""
        refresh = RefreshToken.for_user(self.user)
        data = f"refresh={refresh}"
        response = self.client.post("/auth/refresh/", data, content_type="application/x-www-form-urlencoded")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)


class ResetPasswordAPITestCase(APITestCase):
    """API test case for Reset Password process."""

    def setUp(self):
        self.user = Employee.objects.create_user(
            username="reset_user",
            email="reset@example.com",
            password="oldpassword",
            role="admin"
        )

    def test_request_otp(self):
        data = {
            "step": "1",
            "username": "reset_user",
            "email": "reset@example.com",
            "user_type": "employee"
        }
        response = self.client.post("/auth/reset-password/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_verify_otp(self):
        from user.models import OTP
        from django.contrib.contenttypes.models import ContentType

        # Create a matching OTP
        user_ct = ContentType.objects.get_for_model(self.user)
        otp = OTP.objects.create(
            content_type=user_ct,
            object_id=self.user.id,
            otp_code="123456",
            is_used=False,
        )

        data = {
            "step": "2",
            "username": "reset_user",
            "email": "reset@example.com",
            "otp_code": "123456",
            "user_type": "employee"
        }
        response = self.client.post("/auth/reset-password/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_reset_password(self):
        from user.models import OTP
        from django.contrib.contenttypes.models import ContentType
        import uuid

        # Create a used OTP with valid token
        user_ct = ContentType.objects.get_for_model(self.user)
        token_uuid = uuid.uuid4()

        OTP.objects.create(
            content_type=user_ct,
            object_id=self.user.id,
            otp_code="123456",
            token=token_uuid,
            is_used=True,
        )

        data = {
            "step": "3",
            "token": str(token_uuid),
            "new_password": "newpassword123",
            "repeat_password": "newpassword123"
        }
        response = self.client.post("/auth/reset-password/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

class ToggleUserStatusAPITestCase(APITestCase):
    """API test case for activating/deactivating users."""

    def setUp(self):
        self.admin = Employee.objects.create_user(
            username="admin_user",
            email="admin@example.com",
            password="adminpassword",
            role="admin"
        )
        self.patient = Patient.objects.create_user(
            username="patient1",
            email="patient1@example.com",
            password="patientpassword"
        )
        self.token = RefreshToken.for_user(self.admin).access_token
        self.auth_headers = {"HTTP_AUTHORIZATION": f"Bearer {self.token}"}

    def test_toggle_user_status(self):
        """Test activating/deactivating a user."""
        data = {"isActive": False}
        response = self.client.post(f"/auth/user/{self.patient.id}/toggle-status/", data, **self.auth_headers)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.patient.refresh_from_db()
        self.assertFalse(self.patient.is_active)