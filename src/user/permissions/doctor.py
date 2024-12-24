from .abstract_permission import AbstractPermission

class IsDoctor(AbstractPermission):
    def has_permission(self, request, view):
        # Example: Checking a custom attribute or related model for doctor's status
        if view.action == 'write_report':
            return request.user.is_doctor() and request.user.can_write_report()  # Example of a method you might have
        elif view.action == 'approve_report':
            return request.user.is_doctor() and request.user.can_approve_report()
        return False