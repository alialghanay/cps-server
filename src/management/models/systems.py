from django.db import models

class System(models.Model):
    SYSTEM_TYPE_CHOICES = [
        ('organ', 'Organ'),
        ('cytology', 'Cytology'),
    ]
    name = models.CharField(max_length=255)
    type = models.CharField(max_length=20, choices=SYSTEM_TYPE_CHOICES, default='organ')

    class Meta:
        unique_together = ('name', 'type')
    def __str__(self):
        return f'{self.name} ({self.type})'