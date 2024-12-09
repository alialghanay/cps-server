from django.db import models
from .clinic_data import ClinicData
from .diagnosis import Diagnosis
from .smaple import Sample
from user.models import User, Patient

class File(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='created_files'  
    )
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
        return f"File {self.pk}"