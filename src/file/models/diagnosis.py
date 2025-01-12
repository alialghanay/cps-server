from django.db import models
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType

class Diagnosis(models.Model):
    macroscopic = models.TextField()
    microscopic = models.TextField()
    reserve = models.CharField(
        max_length=50,
        choices=[('positive', 'Positive'), ('negative', 'Negative')],
        default='positive'
    )
    timestamp = models.DateTimeField(auto_now_add=True)
    is_approved = models.BooleanField(default=False)
    diagnosis = models.TextField()
    
    # Generic Foreign Key Fields for data entry
    content_type = models.ForeignKey(ContentType, blank=True, null=True, on_delete=models.SET_NULL)
    
    object_id = models.PositiveIntegerField()
    
    data_entry = GenericForeignKey('content_type', 'object_id')

    sho = models.ForeignKey(
        'user.Doctor',
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='sho_diagnoses'
    )

    referring_doctors = models.ManyToManyField(
        'user.Doctor',
        related_name='referring_diagnoses',
        blank=True
    )


    toummor_type = models.ForeignKey(
        'management.Tumor',
        blank=True,
        null=True,
        on_delete=models.SET_NULL
    )