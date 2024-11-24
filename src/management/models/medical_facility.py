from django.db import models

class MedicalFacility(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField(max_length=100)
    website = models.URLField(max_length=100)
    description = models.TextField()
    department = models.ForeignKey('Department', on_delete=models.CASCADE)
    
    def __str__(self):
        return self.name
    