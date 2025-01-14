from django.db import models
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType

class Diagnosis(models.Model):
    
    macroscopic = models.TextField()
    
    microscopic = models.TextField()
    
    reserve = models.BooleanField(
        default=True,
        help_text="Indicates whether the reserve is positive (True) or negative (False)."
    )
    
    timestamp = models.DateTimeField(auto_now_add=True)
    
    is_approved = models.BooleanField(default=False)
    
    diagnosis = models.TextField()


    toummor_type = models.ForeignKey(
        'management.Tumor',
        blank=True,
        null=True,
        on_delete=models.SET_NULL
    )