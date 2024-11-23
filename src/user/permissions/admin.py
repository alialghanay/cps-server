from . import AbstractPermission

class IsAdmin(AbstractPermission):
    def has_permission(self, request, view):
        return request.user.role == 'admin'