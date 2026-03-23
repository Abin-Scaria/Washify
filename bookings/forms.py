from django import forms
from .models import Booking, WashingPointReview


class BookingForm(forms.ModelForm):
    """
    Booking form for customers
    """
    pickup_address = forms.CharField(
        required=True,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3,
            'placeholder': 'Enter address where our worker should collect and return the car'
        })
    )

    class Meta:
        model = Booking
        fields = ['service', 'washing_point', 'car_model', 'car_number', 'pickup_address', 'booking_date', 'booking_time']
        widgets = {
            'booking_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'booking_time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'service': forms.Select(attrs={'class': 'form-control'}),
            'washing_point': forms.Select(attrs={'class': 'form-control'}),
            'car_model': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Honda City'}),
            'car_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., MH-12-AB-1234'}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

        if user and getattr(user, 'address', None) and not self.is_bound:
            self.fields['pickup_address'].initial = user.address


class WashingPointReviewForm(forms.ModelForm):
    class Meta:
        model = WashingPointReview
        fields = ['rating', 'review']
        widgets = {
            'rating': forms.Select(
                choices=[(i, f"{i} Star{'s' if i > 1 else ''}") for i in range(1, 6)],
                attrs={'class': 'form-control'}
            ),
            'review': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder': 'Share your experience with this washing location'
                }
            ),
        }
