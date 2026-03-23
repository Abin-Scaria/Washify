from django.db.models import Avg
from urllib.parse import quote

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BookingForm, WashingPointReviewForm
from .models import Booking, Service, WashingPoint, WashingPointReview


@login_required
def home_view(request):
    return render(request, 'bookings/home.html')


@login_required
def services_view(request):
    services = Service.objects.all()
    washing_points = WashingPoint.objects.filter(is_active=True).annotate(avg_rating=Avg('reviews__rating'))
    return render(request, 'bookings/services.html', {'services': services, 'washing_points': washing_points})


@login_required
def booking_form_view(request):
    if request.method == 'POST':
        form = BookingForm(request.POST, user=request.user)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            request.user.address = booking.pickup_address
            request.user.save(update_fields=['address'])

            existing_bookings = Booking.objects.filter(
                booking_date=booking.booking_date,
                booking_time=booking.booking_time,
                status__in=['pending', 'confirmed']
            ).count()

            if existing_bookings >= 5:
                messages.error(request, 'Selected time slot is full. Please choose another time.')
                return render(request, 'bookings/booking_form.html', {
                    'form': form,
                    'services': Service.objects.all(),
                    'washing_points': WashingPoint.objects.filter(is_active=True),
                })

            booking.save()
            messages.success(request, f'Booking confirmed! Booking ID: {booking.id}. Complete the payment to confirm pickup.')
            return redirect('payment_gateway', booking_id=booking.id)

        messages.error(request, 'Please correct the errors below.')
    else:
        form = BookingForm(user=request.user)

    services = Service.objects.all()
    washing_points = WashingPoint.objects.filter(is_active=True)

    return render(request, 'bookings/booking_form.html', {
        'form': form,
        'services': services,
        'washing_points': washing_points,
    })


@login_required
def payment_gateway_view(request, booking_id):
    booking = get_object_or_404(
        Booking.objects.select_related('service', 'washing_point'),
        id=booking_id,
        user=request.user,
    )

    if not booking.payment_reference:
        booking.save()

    if request.method == 'POST':
        booking.payment_status = 'paid'
        booking.save(update_fields=['payment_status'])
        messages.success(request, f'Payment recorded for booking #{booking.id}.')
        return redirect('my_bookings')

    upi_payload = (
        f"upi://pay?pa=washify@upi&pn=Washify Car Wash"
        f"&tr={booking.payment_reference}"
        f"&am={booking.total_amount}&cu=INR"
        f"&tn=Booking {booking.id} {booking.service.get_name_display()}"
    )
    qr_code_url = f"https://api.qrserver.com/v1/create-qr-code/?size=240x240&data={quote(upi_payload)}"

    return render(request, 'bookings/payment_gateway.html', {
        'booking': booking,
        'qr_code_url': qr_code_url,
        'upi_payload': upi_payload,
    })


@login_required
def my_bookings_view(request):
    bookings = Booking.objects.filter(user=request.user).select_related('service', 'washing_point')
    reviewed_washing_point_ids = set(
        WashingPointReview.objects.filter(user=request.user).values_list('washing_point_id', flat=True)
    )
    return render(request, 'bookings/my_bookings.html', {
        'bookings': bookings,
        'reviewed_washing_point_ids': reviewed_washing_point_ids,
    })


@login_required
def washing_point_reviews_view(request, washing_point_id):
    washing_point = get_object_or_404(
        WashingPoint.objects.prefetch_related('reviews__user'),
        id=washing_point_id,
        is_active=True,
    )
    has_used_location = Booking.objects.filter(
        user=request.user,
        washing_point=washing_point,
        status='completed'
    ).exists()

    existing_review = WashingPointReview.objects.filter(
        user=request.user,
        washing_point=washing_point
    ).first()

    if request.method == 'POST':
        if not has_used_location:
            messages.error(request, 'You can review a washing location only after completing a service there.')
            return redirect('washing_point_reviews', washing_point_id=washing_point.id)
        if existing_review:
            messages.error(request, 'You have already submitted a review for this washing location.')
            return redirect('washing_point_reviews', washing_point_id=washing_point.id)

        form = WashingPointReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.washing_point = washing_point
            review.save()
            messages.success(request, 'Your rating and review have been saved.')
            return redirect('washing_point_reviews', washing_point_id=washing_point.id)
    else:
        form = WashingPointReviewForm()

    reviews = washing_point.reviews.select_related('user')
    return render(request, 'bookings/washing_point_reviews.html', {
        'washing_point': washing_point,
        'reviews': reviews,
        'form': form,
        'has_used_location': has_used_location,
        'existing_review': existing_review,
    })


@login_required
def admin_dashboard_view(request):
    if request.user.role != 'admin':
        messages.error(request, 'Access denied. Admin only.')
        return redirect('home')

    status_filter = request.GET.get('status', 'all')
    bookings = Booking.objects.select_related('user', 'service', 'washing_point')

    if status_filter != 'all':
        bookings = bookings.filter(status=status_filter)

    context = {
        'bookings': bookings,
        'total_bookings': Booking.objects.count(),
        'pending_bookings': Booking.objects.filter(status='pending').count(),
        'completed_bookings': Booking.objects.filter(status='completed').count(),
        'status_filter': status_filter,
    }

    return render(request, 'bookings/admin_dashboard.html', context)


@login_required
def update_booking_status(request, booking_id):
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
