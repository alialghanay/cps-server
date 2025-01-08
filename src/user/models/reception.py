from .user import User
from django.db import models


class Reception(User):
    class Meta:
        verbose_name = "Reception"
        verbose_name_plural = "Receptions"

    def has_permission(self, action):
        return action in ["create_patient", "view_patient"]