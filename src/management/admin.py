from django.contrib import admin
from .models import Department, MedicalFacility, Tumor, Organ, System, SubOrgan, Cytology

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
