from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Enquiry

@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ['subject', 'user', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['subject', 'message', 'user__username']
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Enquiry Details', {
            'fields': ('user', 'subject', 'message')
        }),
        ('Response', {
            'fields': ('response', 'status')
        }),
    )
