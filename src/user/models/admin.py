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