from .abstract_permission import AbstractPermission

# Doctor Permission
class IsDoctor(AbstractPermission):
    """
    Permission class to check if the user is a doctor or has a doctor-related role.
    """
    allowed_roles = []  # Define this in views or override in subclasses
    
    def has_permission(self, request, view):
        # Admins always have permission
        if request.user.has_role('consultant') or request.user.has_role('specialist'):
            return True

        # Check if the user has any of the allowed roles (dynamically set per view)
        if hasattr(self, 'allowed_roles') and request.user.is_doctor():
            for role in self.allowed_roles:
                if request.user.has_role(role):
                    return True

        return False