from .user import User

class Admin(User):
    class Meta:
        proxy = True

    def has_permission(self, action):
        return True  # Full access