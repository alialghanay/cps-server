from .abstract_permission import AbstractPermission

# Patient Permission
class IsPatient(AbstractPermission):
    """
    Permission class to check if the user is a patient or an admin.
    """
    def has_permission(self, request, view):
        if request.user.has_role("patient"):
            return True
        if request.user.has_role("admin"):
            return True  # Admins can override patient actions
        return False