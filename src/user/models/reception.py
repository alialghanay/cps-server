from .user import User

class Reception(User):
    class Meta:
        proxy = True

    def has_permission(self, action):
        return action in ['create_patient', 'view_patient']