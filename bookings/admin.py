from django.contrib import admin

from .models import Booking, Service, WashingPoint, WashingPointReview


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'duration']
    search_fields = ['name']


@admin.register(WashingPoint)
class WashingPointAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'capacity', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name', 'address']


@admin.register(WashingPointReview)
class WashingPointReviewAdmin(admin.ModelAdmin):
    list_display = ['washing_point', 'user', 'rating', 'updated_at']
    list_filter = ['rating', 'washing_point']
    search_fields = ['washing_point__name', 'user__username', 'review']


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'service', 'car_number', 'pickup_address', 'booking_date', 'booking_time', 'payment_status', 'status']
    list_filter = ['status', 'payment_status', 'booking_date', 'service']
    search_fields = ['user__username', 'car_number', 'car_model', 'pickup_address', 'payment_reference']
    date_hierarchy = 'booking_date'
    ordering = ['-created_at']

    fieldsets = (
        ('Booking Information', {
            'fields': ('user', 'service', 'washing_point')
        }),
        ('Car Details', {
            'fields': ('car_model', 'car_number')
        }),
        ('Pickup & Drop-off', {
            'fields': ('pickup_address',)
        }),
        ('Schedule', {
            'fields': ('booking_date', 'booking_time')
        }),
        ('Status', {
            'fields': ('status', 'payment_status', 'payment_reference', 'admin_notes')
        }),
    )

    readonly_fields = ['payment_reference']
