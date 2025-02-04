from .user import User
from django.db import models

class Patient(User):
    """Custom user model for patients."""
    # Name fields
    middle_name = models.CharField(max_length=50, null=True, blank=True)  # Added

    full_name_in_arabic = models.CharField(max_length=150, null=True, blank=True)  # Added
    mother_name = models.CharField(max_length=50, null=True, blank=True)  # Added

    birth_date = models.DateField(null=True, blank=True)  # Added

    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
    ]

    gender = models.CharField(max_length=6, choices=GENDER_CHOICES, null=True, blank=True)

    nationality = models.ForeignKey('management.National', null=True, blank=True, on_delete=models.SET_NULL)

    id_or_passport = models.CharField(max_length=50, unique=True, null=True, blank=True)
    
    city = models.ForeignKey('management.City', null=True, blank=True, on_delete=models.SET_NULL, related_name='patients_in_city')  # Added

    residence = models.ForeignKey('management.City', null=True, blank=True, on_delete=models.SET_NULL, related_name='patients_in_residence')  # Added
    
    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"

    def can_view_report(self):
        return True