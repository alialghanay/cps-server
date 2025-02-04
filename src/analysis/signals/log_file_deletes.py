from django.db.models.signals import pre_delete
from django.dispatch import receiver
from file.models import File
from analysis.models import ActivityLog

@receiver(pre_delete, sender=File)
def log_file_deletes(sender, instance, **kwargs):
    ActivityLog.objects.create(
        file=instance,
        user=kwargs.get('user'),  # Assuming the user is passed in kwargs
        action="deleted",
        details={"file_no": instance.file_no},
   )