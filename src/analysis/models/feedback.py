# stopped working on this model for no time left
# there's no front end implementation for this model or any business logic that requires it
from django.db import models
from django.contrib.auth import get_user_model
from file.models import File

User = get_user_model()

class Feedback(models.Model):
    file = models.ForeignKey(File, on_delete=models.CASCADE, related_name="feedbacks", null=True, blank=True)
    patient = models.ForeignKey(User, on_delete=models.CASCADE, related_name="feedbacks")
    title = models.CharField(max_length=100)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("file", "patient")

    def __str__(self):
        return f"Feedback for {self.file.file_no} by {self.patient.first_name} {self.patient.last_name}"