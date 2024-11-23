from . import AbstractPermission

class IsDoctor(AbstractPermission):
    def has_permission(self, request, view):
        if view.action == 'write_report':
            return request.user.role == 'doctor' and request.user.can_write_report()
        elif view.action == 'approve_report':
            return request.user.role == 'doctor' and request.user.can_approve_report()
        return False