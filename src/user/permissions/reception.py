from . import AbstractPermission

class IsReception(AbstractPermission):
    def has_permission(self, request, view):
        return request.user.role == 'reception'