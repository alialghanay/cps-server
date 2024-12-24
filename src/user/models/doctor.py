from django.contrib.auth.models import AbstractUser
from django.db import models

class Doctor(AbstractUser):
    # Override groups to avoid clash
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='doctor_users',
        blank=True,
        help_text='The groups this user belongs to.'
    )
    # Override user_permissions to avoid clash
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='doctor_permissions',
        blank=True,
        help_text='Specific permissions for this user.'
    )
    doctor_type = models.CharField(max_length=50, null=True, blank=True)  # Optional specialization
    class Meta:
        verbose_name = "Doctor"
        verbose_name_plural = "Doctors"

    def can_write_report(self):
        return True

    def can_approve_report(self):
        return self.doctor_type == "specialist" 