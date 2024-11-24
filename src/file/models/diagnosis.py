from django.db import models

class Diagnosis(models.Model):
    macroscopic = models.TextField()
    microscopic = models.TextField()
    reserve = models.CharField(max_length=50, choices=('positive', 'negative'), default='positive')
    timestamp = models.DateTimeField(auto_now_add=True)
    isApproved = models.BooleanField(default=False)
    diagnosis = models.TextField()
    sho = models.ForeignKey('Doctor', on_delete=models.CASCADE)
    data_entry = models.ForeignKey('User', on_delete=models.CASCADE)
    referring_doctors = models.ManyToManyField('Doctor', related_name='referring_doctors', blank=True)
    toummor_type = models.ForeignKey('Toummor', on_delete=models.CASCADE)
