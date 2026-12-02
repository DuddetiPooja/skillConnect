from django.contrib import admin
from .models import Job, Application
@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'recruiter', 'experience_level', 'pay_range', 'is_active', 'created_at')
    list_filter = ('experience_level', 'is_active', 'created_at')
    search_fields=('title','description','skills','recruiter__username')
    raw_id_fields = ('recruiter',)
    ordering = ('-created_at',)
@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('job', 'freelancer', 'status', 'resume', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('job__title','freelancer__username','cover_letter')
    ordering = ('-created_at',)
