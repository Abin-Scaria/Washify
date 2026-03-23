from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home_view, name='home'),
    path('services/', views.services_view, name='services'),
    path('washing-points/<int:washing_point_id>/reviews/', views.washing_point_reviews_view, name='washing_point_reviews'),
    path('book/', views.booking_form_view, name='booking_form'),
    path('payment/<int:booking_id>/', views.payment_gateway_view, name='payment_gateway'),
    path('my-bookings/', views.my_bookings_view, name='my_bookings'),
    path('admin-dashboard/', views.admin_dashboard_view, name='admin_dashboard'),
    path('update-status/<int:booking_id>/', views.update_booking_status, name='update_booking_status'),
]
