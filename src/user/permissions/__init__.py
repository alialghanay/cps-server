from abc import ABC, abstractmethod
from rest_framework.permissions import BasePermission

class AbstractPermission(BasePermission, ABC):
    @abstractmethod
    def has_permission(self, request, view):
        pass

from admin import IsAdmin
from reception import IsReception
from doctor import IsDoctor
from patient import IsPatient
__all__ = ['IsAdmin', 'IsReception', 'IsDoctor', 'IsPatient']