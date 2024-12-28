from .abstract_permission import AbstractPermission

class IsPatient(AbstractPermission):
    def has_permission(self, request, view):
        if request.user.is_patient():
            return True
        if request.user.is_admin():
            return True  # Admins can override patient actions
        return False