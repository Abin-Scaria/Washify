from django.db import models
from django.conf import settings

class Service(models.Model):
    """
    Service model for different washing types
    is_priority=True for Deluxe/Tatkal service
    """
    SERVICE_TYPES = (
        ('basic', 'Basic Wash'),
        ('premium', 'Premium Wash'),
        ('deluxe', 'Deluxe Wash (Priority)'),
    )
    
    name = models.CharField(max_length=50, choices=SERVICE_TYPES, unique=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.IntegerField(help_text="Duration in minutes")
    is_priority = models.BooleanField(default=False, help_text="True for Deluxe service")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.get_name_display()
    
    class Meta:
        db_table = 'services'
        ordering = ['price']


class WashingPoint(models.Model):
    """
    Washing Point model for service locations
    """
    name = models.CharField(max_length=100)
    address = models.TextField()
    phone = models.CharField(max_length=15)
    capacity = models.IntegerField(default=10, help_text="Maximum bookings per day")
    is_active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        db_table = 'washing_points'


class Booking(models.Model):
    """
    Booking model with priority logic for Deluxe service
    """
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    )
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='bookings')
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='bookings')
    washing_point = models.ForeignKey(WashingPoint, on_delete=models.SET_NULL, null=True, blank=True, related_name='bookings')
    
    car_model = models.CharField(max_length=100)
    car_number = models.CharField(max_length=20)
    
    booking_date = models.DateField()
    booking_time = models.TimeField()
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    is_priority = models.BooleanField(default=False, help_text="Auto-set for Deluxe bookings")
    
    admin_notes = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        # Auto-set priority flag if service is Deluxe
        if self.service.is_priority:
            self.is_priority = True
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"Booking #{self.id} - {self.user.username} - {self.service.name}"
    
    class Meta:
        db_table = 'bookings'
        ordering = ['-is_priority', '-created_at']  # Priority bookings first