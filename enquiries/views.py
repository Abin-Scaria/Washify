from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Enquiry
from .forms import EnquiryForm, EnquiryResponseForm

@login_required
def submit_enquiry_view(request):
    """
    Customer submits enquiry
    """
    if request.method == 'POST':
        form = EnquiryForm(request.POST)
        if form.is_valid():
            enquiry = form.save(commit=False)
            enquiry.user = request.user
            enquiry.save()
            messages.success(request, 'Your enquiry has been submitted successfully!')
            return redirect('my_enquiries')
    else:
        form = EnquiryForm()
    
    return render(request, 'enquiries/enquiry_form.html', {'form': form})


@login_required
def my_enquiries_view(request):
    """
    Customer views their enquiries
    """
    enquiries = Enquiry.objects.filter(user=request.user)
    return render(request, 'enquiries/my_enquiries.html', {'enquiries': enquiries})


@login_required
def admin_enquiries_view(request):
    """
    Admin views all enquiries
    """
    if request.user.role != 'admin':
        messages.error(request, 'Access denied. Admin only.')
        return redirect('home')
    
    status_filter = request.GET.get('status', 'all')
    
    if status_filter == 'all':
        enquiries = Enquiry.objects.select_related('user')
    else:
        enquiries = Enquiry.objects.filter(status=status_filter).select_related('user')
    
    pending_count = Enquiry.objects.filter(status='pending').count()
    resolved_count = Enquiry.objects.filter(status='resolved').count()
    
    context = {
        'enquiries': enquiries,
        'pending_count': pending_count,
        'resolved_count': resolved_count,
        'status_filter': status_filter
    }
    
    return render(request, 'enquiries/admin_enquiries.html', context)


@login_required
def respond_enquiry_view(request, enquiry_id):
    """
    Admin responds to enquiry
    """
    if request.user.role != 'admin':
        messages.error(request, 'Access denied.')
        return redirect('home')
    
    enquiry = get_object_or_404(Enquiry, id=enquiry_id)
    
    if request.method == 'POST':
        form = EnquiryResponseForm(request.POST, instance=enquiry)
        if form.is_valid():
            enquiry = form.save(commit=False)
            enquiry.status = 'resolved'
            enquiry.save()
            messages.success(request, 'Response sent successfully!')
            return redirect('admin_enquiries')
    else:
        form = EnquiryResponseForm(instance=enquiry)
    
    return render(request, 'enquiries/respond_enquiry.html', {'form': form, 'enquiry': enquiry})
