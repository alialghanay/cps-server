from .abstract_permission import AbstractPermission

class IsAdmin(AbstractPermission):
    def has_permission(self, request, view):
        # Check if the user is a superuser (for admin access)
        return request.user.is_superuser