from django.contrib import admin
from .models.medical_facility import MedicalFacility
from .models.tumor import Tumor

@admin.register(MedicalFacility)
class MedicalFacilityAdmin(admin.ModelAdmin):
    pass

@admin.register(Tumor)
class TumorAdmin(admin.ModelAdmin):
    pass