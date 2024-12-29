from django.db import models
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey
from .clinic_data import ClinicData
from .diagnosis import Diagnosis
from .smaple import Sample
from user.models import Patient

class File(models.Model):
    """Model for File."""

    # Generic Foreign Key for the user who created the file
    content_type = models.ForeignKey(
        ContentType, 
        blank=True,
        null=True,
        on_delete=models.SET_NULL, 
        limit_choices_to={
            'model__in': ['admin', 'doctor', 'reception']
        }
    )
    object_id = models.PositiveIntegerField()
    created_by = GenericForeignKey('content_type', 'object_id')

    # patient that the file belongs
    patient = models.ForeignKey(
        Patient,
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='patient_files'
    )

    clinic_data = models.ForeignKey(ClinicData, blank=True, null=True, on_delete=models.SET_NULL)
    
    diagnosis = models.ForeignKey(Diagnosis, blank=True, null=True, on_delete=models.SET_NULL)
    
    sample = models.ManyToManyField(Sample)
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"File {self.pk} created by {self.created_by}"