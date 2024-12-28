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
        ('famale', 'Famale'),
    ]

    gerder = models.CharField(max_length=6, choices=GENDER_CHOICES, null=True, blank=True)  # Added

    nationality = models.ForeignKey('management.National', null=True, blank=True, on_delete=models.SET_NULL)  # Changed to SET_NULL

    national_id = models.CharField(max_length=11, null=True, blank=True)  # Added

    passport_number = models.CharField(max_length=50, null=True, blank=True)  # Added
    
    city = models.ForeignKey('management.City', null=True, blank=True, on_delete=models.SET_NULL, related_name='patients_in_city')  # Added

    residence = models.ForeignKey('management.City', null=True, blank=True, on_delete=models.SET_NULL, related_name='patients_in_residence')  # Added
    
    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"

    def can_view_report(self):
        return True
    # # Override groups to avoid clash
    # groups = models.ManyToManyField(
    #     'auth.Group',
    #     related_name='patient_users',
    #     blank=True,
    #     help_text='The groups this user belongs to.'
    # )
    # # Override user_permissions to avoid clash
    # user_permissions = models.ManyToManyField(
    #     'auth.Permission',
    #     related_name='patient_permissions',
    #     blank=True,
    #     help_text='Specific permissions for this user.'
    # )