from django.db import models

class ClinicData(models.Model):
    """Model for ClinicData."""

    histroy = models.CharField()
    
    medical_facility = models.ForeignKey('management.MedicalFacility', blank=True, null=True, on_delete=models.SET_NULL)
    
    department = models.ForeignKey('management.Department', blank=True, null=True, on_delete=models.SET_NULL)
    
    doctor = models.ForeignKey('user.Doctor', blank=True, null=True, on_delete=models.SET_NULL)
    
    hiv_status = models.BooleanField()
    hcv_status = models.BooleanField()
    hbv_status = models.BooleanField()
    
    def __str__(self):
        return self.histroy