from . import AbstractPermission

class IsPatient(AbstractPermission):
    def has_permission(self, request, view):
        return request.user.role == 'patient' and view.action == 'view_report'