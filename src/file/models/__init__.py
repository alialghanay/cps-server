from django.db import models
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey
from .clinic_data import ClinicData
from .diagnosis import Diagnosis
from .smaple import Sample
from user.models import Patient

class File(models.Model):
    content_type = models.ForeignKey(
        ContentType, 
        on_delete=models.CASCADE, 
        limit_choices_to={
            'model__in': ['admin', 'doctor', 'reception']
        }
    )
    object_id = models.PositiveIntegerField()
    created_by = GenericForeignKey('content_type', 'object_id')

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name='patient_files'
    )
    clinic_data = models.ForeignKey(ClinicData, on_delete=models.CASCADE)
    diagnosis = models.ForeignKey(Diagnosis, on_delete=models.CASCADE)
    sample = models.ManyToManyField(Sample)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"File {self.pk} created by {self.created_by}"