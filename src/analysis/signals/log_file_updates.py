from django.db.models.signals import pre_save
from django.dispatch import receiver
from file.models import File
from analysis.models import ActivityLog

@receiver(pre_save, sender=File)
def log_file_updates(sender, instance, **kwargs):
    if instance.pk:  # If file exists
        old_file = File.objects.get(pk=instance.pk)
        changes = {}

        if old_file.status != instance.status:
            changes["status"] = {"old": old_file.status, "new": instance.status}
        
        if old_file.diagnosis != instance.diagnosis:
            changes["diagnosis"] = {"old": old_file.diagnosis, "new": instance.diagnosis}

        if changes:
            ActivityLog.objects.create(
                file=instance,
                user=instance.updated_by,  # Assuming you track updates
                action="updated",
                details=changes,
            )