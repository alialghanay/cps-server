from django.core.exceptions import ValidationError
from django.db import models
from .systems import System

class Cytology(models.Model):
    name = models.CharField(max_length=255)
    system = models.ForeignKey(System, on_delete=models.CASCADE, related_name="cytologies")

    def clean(self):
        if self.system.type != 'cytology':
            raise ValidationError(f"The system '{self.system.name}' must have type 'cytology'.")

    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.system.name})"

# class SubCytology(models.Model):
#     name = models.CharField(max_length=255)
#     cytology = models.ForeignKey(Cytology, on_delete=models.CASCADE, related_name="subcytologies")

#     def __str__(self):
#         return f"{self.code} - {self.name}" if self.code else self.name