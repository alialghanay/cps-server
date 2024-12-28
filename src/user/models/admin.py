from .user import User
from django.db import models

class Admin(User):
    """Custom user model for admins."""
    # Override groups to avoid clash
    class Meta:
        verbose_name = "Admin"
        verbose_name_plural = "Admins"

    def has_permission(self, action):
        return True 
    # groups = models.ManyToManyField(
    #     'auth.Group',
    #     related_name='admin_users',
    #     blank=True,
    #     help_text='The groups this user belongs to.'
    # )
    # # Override user_permissions to avoid clash
    # user_permissions = models.ManyToManyField(
    #     'auth.Permission',
    #     related_name='admin_permissions',
    #     blank=True,
    #     help_text='Specific permissions for this user.'
    # )