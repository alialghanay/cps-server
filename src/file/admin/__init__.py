from django.contrib import admin
from file.models import ClinicData, Diagnosis, File, Sample

# Register your models here.
@admin.register(ClinicData)
class ClinicDataAdmin(admin.ModelAdmin):
    pass

@admin.register(Diagnosis)
class DiagnosisAdmin(admin.ModelAdmin):
    pass

@admin.register(File)
class FileAdmin(admin.ModelAdmin):
    pass

@admin.register(Sample)
class SampleAdmin(admin.ModelAdmin):
    pass
