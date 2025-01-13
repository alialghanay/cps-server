from .user import User
from django.db import models


class Employee(User):
    """Generic Employee model with roles like Admin, Reception, and Data Entry."""
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('reception', 'Reception'),
        ('data_entry', 'Data Entry'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

    class Meta:
        verbose_name = "Employee"
        verbose_name_plural = "Employees"

    def has_permission(self, action):
        if self.role == 'admin':
            return True 
        elif self.role == 'reception':
            return action in ["create_patient", "view_patient"]
        elif self.role == 'data_entry':
            return action in ["enter_data"]
        return False

