from .abstract_permission import AbstractPermission

class IsDoctor(AbstractPermission):
    def has_permission(self, request, view):
        if request.user.is_doctor():
            if view.action == 'write_report':
                return request.user.can_write_report()
            elif view.action == 'approve_report':
                return request.user.can_approve_report()
        elif request.user.is_admin():
            return True  # Admins can override doctor actions
        return False