from .abstract_permission import AbstractPermission

class IsReception(AbstractPermission):
    def has_permission(self, request, view):
        # Assuming reception can be determined based on a boolean or method
        return request.user.is_reception()