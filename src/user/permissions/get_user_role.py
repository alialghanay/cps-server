from user.models import Admin, Doctor, Reception, Patient
import logging

logger = logging.getLogger(__name__)

def get_user_role(self, user):
        """
        Identify which role the user belongs to (Admin, Doctor, Reception, Patient).
        """
        if isinstance(user, Admin):
            return 'Admin'
        elif isinstance(user, Doctor):
            return 'Doctor'
        elif isinstance(user, Reception):
            return 'Reception'
        elif isinstance(user, Patient):
            return 'Patient'
        else:
            logger.warning(f"Unknown role for user: {user}")
            return None