from .abstract_permission import AbstractPermission

class IsReception(AbstractPermission):
    def has_permission(self, request, view):
        if request.user.is_reception():
            return True
        if request.user.is_admin():
            return True  
        return False