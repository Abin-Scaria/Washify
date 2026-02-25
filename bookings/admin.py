from django.contrib import admin
from .models import Service, WashingPoint, Booking

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'duration', 'is_priority']
    list_filter = ['is_priority']
    search_fields = ['name']

@admin.register(WashingPoint)
class WashingPointAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'capacity', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name', 'address']

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'service', 'car_number', 'booking_date', 'booking_time', 'status', 'is_priority']
    list_filter = ['status', 'is_priority', 'booking_date', 'service']
    search_fields = ['user__username', 'car_number', 'car_model']
    date_hierarchy = 'booking_date'
    ordering = ['-is_priority', '-created_at']
    
    fieldsets = (
        ('Booking Information', {
            'fields': ('user', 'service', 'washing_point')
        }),
        ('Car Details', {
            'fields': ('car_model', 'car_number')
        }),
        ('Schedule', {
            'fields': ('booking_date', 'booking_time')
        }),
        ('Status', {
            'fields': ('status', 'is_priority', 'admin_notes')
        }),
    )
    
    readonly_fields = ['is_priority']

