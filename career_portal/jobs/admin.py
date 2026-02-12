from django.contrib import admin
from .models import Job, Application

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'department', 'location', 'status', 'created_at')
    list_filter = ('status', 'department')
    search_fields = ('title', 'department')
    list_editable = ('status',)


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'job', 'status', 'applied_at')
    list_filter = ('status', 'job')
    search_fields = ('full_name', 'email')
    list_editable = ('status',)
