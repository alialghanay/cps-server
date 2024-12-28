from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    """Base user model to handle shared user fields."""
    phone_number = models.CharField(max_length=15, null=True, blank=True)
    address = models.TextField(null=True, blank=True)

    def is_admin(self):
        return hasattr(self, 'admin')

    def is_doctor(self):
        return hasattr(self, 'doctor')

    def is_patient(self):
        return hasattr(self, 'patient')

    def is_reception(self):
        return hasattr(self, 'reception')