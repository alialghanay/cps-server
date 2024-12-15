from django.core.exceptions import ValidationError
from django.db import models
from .systems import System

class Organ(models.Model):
    name = models.CharField(max_length=255)
    system = models.ForeignKey(System, on_delete=models.CASCADE, related_name="organs")

    def clean(self):
        if self.system.type != 'organ':
            raise ValidationError(f"The system '{self.system.name}' must have type 'organ'.")

    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.system.name})"

class SubOrgan(models.Model):
    name = models.CharField(max_length=255)
    organ = models.ForeignKey(Organ, on_delete=models.CASCADE, related_name="suborgans")

    def __str__(self):
        return f"{self.name} - {self.organ}"