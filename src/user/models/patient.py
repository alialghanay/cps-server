from django.contrib.auth.models import AbstractUser
from django.db import models

class Patient(AbstractUser):
    # Override groups to avoid clash
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='patient_users',
        blank=True,
        help_text='The groups this user belongs to.'
    )
    # Override user_permissions to avoid clash
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='patient_permissions',
        blank=True,
        help_text='Specific permissions for this user.'
    )
    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"

    def can_view_report(self):
        return True