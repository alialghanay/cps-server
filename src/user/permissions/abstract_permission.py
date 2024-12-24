from abc import abstractmethod
from rest_framework.permissions import BasePermission

class AbstractPermission(BasePermission):
    @abstractmethod
    def has_permission(self, request, view):
        pass