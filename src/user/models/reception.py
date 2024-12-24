from django.contrib.auth.models import AbstractUser
from django.db import models


class Reception(AbstractUser):
    # Override groups to avoid clash
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='reception_users',
        blank=True,
        help_text='The groups this user belongs to.'
    )
    # Override user_permissions to avoid clash
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='reception_permissions',
        blank=True,
        help_text='Specific permissions for this user.'
    )
    class Meta:
        verbose_name = "Reception"
        verbose_name_plural = "Receptions"

    def has_permission(self, action):
        return action in ["create_patient", "view_patient"]