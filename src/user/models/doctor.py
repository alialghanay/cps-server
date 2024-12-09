from .user import User

class Doctor(User):
    class Meta:
        proxy = True

    def can_write_report(self):
        return True

    def can_approve_report(self):
        return self.role == 'doctor'