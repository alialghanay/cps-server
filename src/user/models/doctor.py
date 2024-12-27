from django.contrib.auth.models import AbstractUser
from django.db import models

class Doctor(AbstractUser):
    """Custom user model for doctors."""
    # Name fields
    first_name = models.CharField(max_length=50, null=True, blank=True)  # Inherited from AbstractUser
    middle_name = models.CharField(max_length=50, null=True, blank=True)  # Added
    last_name = models.CharField(max_length=50, null=True, blank=True)  # Inherited from AbstractUser

    # Contact and address
    phone_number = models.CharField(max_length=15, null=True, blank=True)  # Added
    address = models.TextField(null=True, blank=True)  # Added

    # Role (doctor type) - SHO, Specialist, Consultant
    ROLE_CHOICES = [
        ('sho', 'SHO'),
        ('specialist', 'Specialist'),
        ('consultant', 'Consultant'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, null=True, blank=True)  # Added doctor type

    # Email (inherited from AbstractUser but can be set unique)
    email = models.EmailField(unique=True, null=True, blank=True)  # Ensure unique email for each doctor

    # Groups and permissions (overridden to avoid clash)
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='doctor_users',
        blank=True,
        help_text='The groups this user belongs to.'
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='doctor_permissions',
        blank=True,
        help_text='Specific permissions for this user.'
    )

    class Meta:
        verbose_name = "Doctor"
        verbose_name_plural = "Doctors"

    # Methods to check permissions
    def can_write_report(self):
        return True

    def can_approve_report(self):
        return self.role == "specialist" or self.role == "consultant"  # Updated based on role