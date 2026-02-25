from django import forms
from .models import Booking

class BookingForm(forms.ModelForm):
    """
    Booking form for customers
    """
    class Meta:
        model = Booking
        fields = ['service', 'washing_point', 'car_model', 'car_number', 'booking_date', 'booking_time']
        widgets = {
            'booking_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'booking_time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'service': forms.Select(attrs={'class': 'form-control'}),
            'washing_point': forms.Select(attrs={'class': 'form-control'}),
            'car_model': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Honda City'}),
            'car_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., MH-12-AB-1234'}),
        }
