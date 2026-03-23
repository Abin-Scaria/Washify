from decimal import Decimal, ROUND_HALF_UP

from django.conf import settings
from django.db import models


class Service(models.Model):
    """
    Service model for different washing types.
    Stored price is the final customer-facing amount including GST.
    """

    SERVICE_TYPES = (
        ('basic', 'Basic Wash'),
        ('premium', 'Premium Wash'),
        ('deluxe', 'Deluxe Wash'),
    )

    name = models.CharField(max_length=50, choices=SERVICE_TYPES, unique=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.IntegerField(help_text="Duration in minutes")
    is_priority = models.BooleanField(default=False, help_text="Reserved for custom scheduling rules")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    GST_RATE = Decimal('0.18')

    def __str__(self):
        return self.get_name_display()

    @property
    def taxable_amount(self):
        divisor = Decimal('1.00') + self.GST_RATE
        return (self.price / divisor).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

    @property
    def gst_amount(self):
        return (self.price - self.taxable_amount).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

    class Meta:
        db_table = 'services'
        ordering = ['price']


class WashingPoint(models.Model):
    """
    Washing Point model for service locations.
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

    @property
    def average_rating(self):
        reviews = self.reviews.all()
        if not reviews.exists():
            return None
        return reviews.aggregate(models.Avg('rating'))['rating__avg']

    class Meta:
        db_table = 'washing_points'


class Booking(models.Model):
    """
    Booking model with payment metadata.
    """

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    )
    PAYMENT_STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('paid', 'Paid'),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='bookings')
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='bookings')
    washing_point = models.ForeignKey(WashingPoint, on_delete=models.SET_NULL, null=True, blank=True, related_name='bookings')

    car_model = models.CharField(max_length=100)
    car_number = models.CharField(max_length=20)
    pickup_address = models.TextField(help_text="Customer pickup and drop-off address")

    booking_date = models.DateField()
    booking_time = models.TimeField()

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    is_priority = models.BooleanField(default=False, help_text="Reserved for custom scheduling rules")
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default='pending')
    payment_reference = models.CharField(max_length=50, blank=True, null=True)

    admin_notes = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.payment_reference and self.user_id and self.service_id:
            car_suffix = (self.car_number or '0000')[-4:]
            self.payment_reference = f"PAY-{self.user_id}-{self.service_id}-{car_suffix}".upper()
        super().save(*args, **kwargs)

    @property
    def taxable_amount(self):
        return self.service.taxable_amount

    @property
    def gst_amount(self):
        return self.service.gst_amount

    @property
    def total_amount(self):
        return self.service.price

    def __str__(self):
        return f"Booking #{self.id} - {self.user.username} - {self.service.name}"

    class Meta:
        db_table = 'bookings'
        ordering = ['-created_at']


class WashingPointReview(models.Model):
    """
    Customer review for a washing point.
    Only customers who completed a booking at that location should create one.
    """

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='washing_point_reviews')
    washing_point = models.ForeignKey(WashingPoint, on_delete=models.CASCADE, related_name='reviews')
    rating = models.PositiveSmallIntegerField()
    review = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'washing_point_reviews'
        ordering = ['-updated_at']
        constraints = [
            models.UniqueConstraint(fields=['user', 'washing_point'], name='unique_user_washing_point_review')
        ]

    def __str__(self):
        return f"{self.washing_point.name} review by {self.user.username}"
