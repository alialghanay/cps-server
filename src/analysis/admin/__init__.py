from django.contrib import admin
from analysis.models import ActivityLog, Feedback

@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    pass

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    pass