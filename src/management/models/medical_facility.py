from django.db import models

class MedicalFacility(models.Model):
    Medical_Facility_TYPE_CHOICES = [
        ('hospital', 'Hospital - مستشفى'),
        ('clinic', 'Clinic - عيادة'),
        ('laboratory', 'Laboratory - مختبر'),
        ('diagnostic_center', 'Diagnostic Center - مركز التشخيص'),
        ('pharmacy', 'Pharmacy - صيدلية'),
        ('nursing_home', 'Nursing Home - دار رعاية المسنين'),
        ('rehabilitation_center', 'Rehabilitation Center - مركز إعادة التأهيل'),
        ('healthcare_center', 'Healthcare Center - مركز الرعاية الصحية'),
        ('urgent_care', 'Urgent Care - الرعاية العاجلة'),
        ('specialized_hospital', 'Specialized Hospital - مستشفى متخصص'),
        ('mental_health_facility', 'Mental Health Facility - مركز الصحة النفسية'),
        ('surgical_center', 'Surgical Center - مركز جراحة'),
        ('imaging_center', 'Imaging Center - مركز التصوير'),
        ('blood_bank', 'Blood Bank - بنك الدم'),
        ('dialysis_center', 'Dialysis Center - مركز غسيل الكلى'),
        ('medical_office', 'Medical Office - مكتب طبي'),
        ('other', 'Other - أخرى'),
    ]
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=100, null=True, blank=True)
    phone = models.CharField(max_length=20, null=True, blank=True)
    email = models.EmailField(max_length=100, null=True, blank=True)
    website = models.URLField(max_length=100, null=True, blank=True)
    type = models.CharField(max_length=32, choices=Medical_Facility_TYPE_CHOICES, default='other')
    
    def __str__(self):
        return self.name
    