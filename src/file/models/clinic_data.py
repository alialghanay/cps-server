from django.db import models

class ClinicData(models.Model):
    histroy = models.CharField()
    medical_facility = models.ForeignKey('management.MedicalFacility', default=1, on_delete=models.CASCADE)
    department = models.ForeignKey('management.Department', on_delete=models.CASCADE)
    doctor = models.ForeignKey('user.Doctor', on_delete=models.CASCADE)
    hiv_status = models.BooleanField()
    hcv_status = models.BooleanField()
    hbv_status = models.BooleanField()
    
    def __str__(self):
        return self.histroy