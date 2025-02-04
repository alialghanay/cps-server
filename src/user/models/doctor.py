from .user import User
from django.db import models

class Doctor(User):
    """Custom user model for doctors."""
    # Name fields
    middle_name = models.CharField(max_length=50, null=True, blank=True)  # Added

    # Role (doctor type) - SHO, Specialist, Consultant
    ROLE_CHOICES = [
        ('sho', 'SHO'),
        ('specialist', 'Specialist'),
        ('consultant', 'Consultant'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, null=True, blank=True)  # Added doctor type

    class Meta:
        verbose_name = "Doctor"
        verbose_name_plural = "Doctors"

    # Methods to check permissions
    def can_write_report(self):
        return True

    def can_approve_report(self):
        return self.role == "specialist" or self.role == "consultant"  
    def __str__(self):
        return f"{self.first_name} {self.last_name}"