from .abstract_permission import AbstractPermission

class IsPatient(AbstractPermission):
    def has_permission(self, request, view):
        # Example: Check for patient-related condition
        return request.user.is_patient() and view.action == 'view_report'  # Example of a method you might have