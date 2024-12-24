from django.db import models
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey
from datetime import timedelta
from django.utils.timezone import now
import random


class OTP(models.Model):
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    user = GenericForeignKey('content_type', 'object_id')

    otp_code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    is_used = models.BooleanField(default=False)

    def is_valid(self):
        """Check if OTP is valid (within 5 minutes and not used)."""
        return not self.is_used and self.created_at >= now() - timedelta(minutes=5)

    @staticmethod
    def generate_otp():
        """Generate a random 6-digit OTP."""
        return f"{random.randint(100000, 999999)}"