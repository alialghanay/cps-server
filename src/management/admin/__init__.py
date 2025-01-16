from django.contrib import admin
from management.models import (
    MedicalFacility,
    Tumor,
    Organ,
    System,
    SubOrgan,
    Department,
    Cytology,
    National,
    City
)

@admin.register(MedicalFacility)
class MedicalFacilityAdmin(admin.ModelAdmin):
    pass

@admin.register(Tumor)
class TumorAdmin(admin.ModelAdmin):
    pass

@admin.register(Organ)
class OrganAdmin(admin.ModelAdmin):
    pass

@admin.register(System)
class SystemAdmin(admin.ModelAdmin):
    pass

@admin.register(SubOrgan)
class SubOrganAdmin(admin.ModelAdmin):
    pass

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    pass

@admin.register(Cytology)
class CytologyAdmin(admin.ModelAdmin):
    pass

@admin.register(National)
class NationalAdmin(admin.ModelAdmin):
    pass

@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    pass
