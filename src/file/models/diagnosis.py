from django.db import models


class Diagnosis(models.Model):
    macroscopic = models.TextField()
    microscopic = models.TextField()
    reserve = models.CharField(
        max_length=50,
        choices=[('positive', 'Positive'), ('negative', 'Negative')],
        default='positive'
    )
    timestamp = models.DateTimeField(auto_now_add=True)
    isApproved = models.BooleanField(default=False)
    diagnosis = models.TextField()
    sho = models.ForeignKey(
        'user.Doctor',
        on_delete=models.CASCADE,
        related_name='sho_diagnoses'
    )
    data_entry = models.ForeignKey(
        'user.User',
        on_delete=models.CASCADE,
        related_name='data_entry_diagnoses'
    )
    referring_doctors = models.ManyToManyField(
        'user.Doctor',
        related_name='referring_diagnoses',
        blank=True
    )
    toummor_type = models.ForeignKey(
        'management.Tumor',
        on_delete=models.CASCADE
    )
