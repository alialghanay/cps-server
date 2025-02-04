from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Base user model to handle shared user fields."""
    phone_number = models.CharField(max_length=15, null=True, blank=True, unique=True)
    address = models.TextField(null=True, blank=True)

    def has_role(self, role):
        """Check if the user has a specific role."""
        if hasattr(self, 'employee') and self.employee.role == role:
            return True
        elif hasattr(self, 'doctor') and self.doctor.role == role:
            return True
        return False

    def is_employee(self):
        """Check if the user is an employee (admin, reception, data_entry, etc.)."""
        return hasattr(self, 'employee')

    def is_doctor(self):
        """Check if the user is a doctor."""
        return hasattr(self, 'doctor')

    def is_patient(self):
        """Check if the user is a patient."""
        return hasattr(self, 'patient')