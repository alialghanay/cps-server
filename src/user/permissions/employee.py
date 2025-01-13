from .abstract_permission import AbstractPermission


class IsEmployeeRole(AbstractPermission):
    """
    Permission class to check if the user has a specific employee role.
    Dynamically checks for the required role or if the user is an admin.
    """

    allowed_roles = ['data_entry', 'reception', 'sho', 'specialist', 'consultant']  # Default roles

    def has_permission(self, request, view):
        # Admins always have permission
        if request.user.has_role('admin'):
            return True

        # Check if the user has any of the allowed roles
        if hasattr(self, 'allowed_roles') and request.user.is_employee():
            for role in self.allowed_roles:
                if request.user.has_role(role):
                    return True

        return False
