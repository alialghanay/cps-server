from .user import User

class Patient(User):
    class Meta:
        proxy = True

    def can_view_report(self):
        return True