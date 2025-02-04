from django.db.models.signals import post_save
from django.dispatch import receiver
from file.models import File
from analysis.models import ActivityLog

@receiver(post_save, sender=File)
def log_file_creation(sender, instance, created, **kwargs):
    if created:
        ActivityLog.objects.create(
            file=instance,
            user=instance.created_by,  # Assuming you have a `created_by` field
            action="created",
            details={"file_no": instance.file_no, "status": instance.status},
        )



