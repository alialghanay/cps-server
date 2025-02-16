# stopped working on this model for no time left
# there's no front end implementation for this model or any business logic that requires it
from django.db import models
from django.contrib.auth import get_user_model
from file.models import File

User = get_user_model()

class ActivityLog(models.Model):
    ACTION_CHOICES = [
        ("created", "File Created"),
        ("updated", "File Updated"),
        ("viewed", "File Viewed"),
        ("downloaded", "File Downloaded"),
        ("status_changed", "File Status Changed"),
        ("deleted", "File Deleted"),
    ]

    file = models.ForeignKey(File, on_delete=models.CASCADE, related_name="logs")
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    action = models.CharField(max_length=20, choices=ACTION_CHOICES)
    timestamp = models.DateTimeField(auto_now_add=True)
    details = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f"{self.user} {self.get_action_display()} {self.file.file_no} on {self.timestamp}"