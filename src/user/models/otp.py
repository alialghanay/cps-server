from django.db import models
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey
from datetime import timedelta
from django.utils.timezone import now
import random
import uuid


class OTP(models.Model):
    """One-time password model."""
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)

    object_id = models.PositiveIntegerField()

    user = GenericForeignKey('content_type', 'object_id')

    otp_code = models.CharField(max_length=6)

    token = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    created_at = models.DateTimeField(auto_now_add=True)

    is_used = models.BooleanField(default=False)

    EXPIRATION_TIME = timedelta(minutes=10)

    def is_token_valid(self):
        """Check if token is valid (within expiration time)."""
        return self.created_at >= now() - self.EXPIRATION_TIME

    def is_valid(self):
        """Check if OTP is valid (within 5 minutes and not used)."""
        return not self.is_used and self.created_at >= now() - timedelta(minutes=5)

    @staticmethod
    def generate_otp():
        """Generate a random 6-digit OTP."""
        return f"{random.randint(100000, 999999)}"