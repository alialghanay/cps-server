from .abstract_permission import AbstractPermission

class IsAdmin(AbstractPermission):
    def has_permission(self, request, view):
        return request.user.is_admin()