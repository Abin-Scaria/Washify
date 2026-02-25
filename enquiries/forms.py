from django import forms
from .models import Enquiry

class EnquiryForm(forms.ModelForm):
    """
    Form for customer to submit enquiry
    """
    class Meta:
        model = Enquiry
        fields = ['subject', 'message']
        widgets = {
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter subject'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Enter your message'}),
        }


class EnquiryResponseForm(forms.ModelForm):
    """
    Form for admin to respond to enquiry
    """
    class Meta:
        model = Enquiry
        fields = ['response']
        widgets = {
            'response': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Enter response'}),
        }
