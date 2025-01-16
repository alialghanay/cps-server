from django.contrib import admin
from user.models import Employee, Doctor, Patient, User, OTP

class GroupInline(admin.TabularInline):
    model = User.groups.through  # This links the User model and Group model
    extra = 1  # Number of empty inline forms to show

@admin.register(Employee)
class AdminAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'is_active', 'is_staff')
    search_fields = ('username', 'email')


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'role', 'is_active')
    search_fields = ('username', 'email')


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'is_active')
    search_fields = ('username', 'email')

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'is_active')
    search_fields = ('username', 'email')
    inlines = [GroupInline]  # Add GroupInline here to show groups in the User form

@admin.register(OTP)
class OTPAdmin(admin.ModelAdmin):
    pass