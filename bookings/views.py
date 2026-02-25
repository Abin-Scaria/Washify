from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Q
from datetime import datetime
from .models import Service, Booking, WashingPoint
from .forms import BookingForm

@login_required
def home_view(request):
    """
    Home page for customers
    """
    return render(request, 'bookings/home.html')


@login_required
def services_view(request):
    """
    Display all available services
    """
    services = Service.objects.all()
    return render(request, 'bookings/services.html', {'services': services})


@login_required
def booking_form_view(request):
    """
    Booking form with priority logic for Deluxe service
    """
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            
            # Get selected service
            service = booking.service
            
            # Check slot availability for non-priority bookings
            if not service.is_priority:
                # Count bookings for selected date and time
                existing_bookings = Booking.objects.filter(
                    booking_date=booking.booking_date,
                    booking_time=booking.booking_time,
                    status__in=['pending', 'confirmed']
                ).exclude(is_priority=True).count()
                
                # Assume max 5 slots per time slot
                if existing_bookings >= 5:
                    messages.error(request, 'Selected time slot is full. Please choose another time or book Deluxe service.')
                    return render(request, 'bookings/booking_form.html', {'form': form, 'services': Service.objects.all()})
            
            # Priority flag is auto-set in model save method
            booking.save()
            
            messages.success(request, f'Booking confirmed! Booking ID: {booking.id}')
            return redirect('my_bookings')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = BookingForm()
    
    services = Service.objects.all()
    washing_points = WashingPoint.objects.filter(is_active=True)
    
    return render(request, 'bookings/booking_form.html', {
        'form': form,
        'services': services,
        'washing_points': washing_points
    })


@login_required
def my_bookings_view(request):
    """
    Customer's booking history
    """
    bookings = Booking.objects.filter(user=request.user).select_related('service', 'washing_point')
    return render(request, 'bookings/my_bookings.html', {'bookings': bookings})


@login_required
def admin_dashboard_view(request):
    """
    Admin dashboard with booking management
    Only accessible by admin users
    """
    if request.user.role != 'admin':
        messages.error(request, 'Access denied. Admin only.')
        return redirect('home')
    
    # Get filter parameters
    status_filter = request.GET.get('status', 'all')
    priority_filter = request.GET.get('priority', 'all')
    
    # Base query
    bookings = Booking.objects.select_related('user', 'service', 'washing_point')
    
    # Apply filters
    if status_filter != 'all':
        bookings = bookings.filter(status=status_filter)
    
    if priority_filter == 'priority':
        bookings = bookings.filter(is_priority=True)
    elif priority_filter == 'normal':
        bookings = bookings.filter(is_priority=False)
    
    # Statistics
    total_bookings = Booking.objects.count()
    pending_bookings = Booking.objects.filter(status='pending').count()
    priority_bookings = Booking.objects.filter(is_priority=True).count()
    completed_bookings = Booking.objects.filter(status='completed').count()
    
    context = {
        'bookings': bookings,
        'total_bookings': total_bookings,
        'pending_bookings': pending_bookings,
        'priority_bookings': priority_bookings,
        'completed_bookings': completed_bookings,
        'status_filter': status_filter,
        'priority_filter': priority_filter
    }
    
    return render(request, 'bookings/admin_dashboard.html', context)


@login_required
def update_booking_status(request, booking_id):
    """
    Admin can update booking status
    """
    if request.user.role != 'admin':
        messages.error(request, 'Access denied.')
        return redirect('home')
    
    booking = get_object_or_404(Booking, id=booking_id)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Booking.STATUS_CHOICES):
            booking.status = new_status
            booking.save()
            messages.success(request, f'Booking #{booking.id} status updated to {new_status}')
    
    return redirect('admin_dashboard')