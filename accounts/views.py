from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .forms import UserRegistrationForm
import json


def landing_view(request):
    """
    Public home/landing page. Redirects logged-in users to app home.
    """
    if request.user.is_authenticated:
        if request.user.role == 'admin':
            return redirect('admin_dashboard')
        return redirect('home')
    return render(request, 'landing.html')


def register_view(request):
    """
    Customer registration view
    """
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.role = 'customer'  # Default role
            user.save()
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
        else:
            messages.error(request, 'Registration failed. Please check the form.')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'accounts/register.html', {'form': form})


@csrf_exempt
def login_view(request):
    """
    Login view with AJAX support and role-based redirect
    """
    if request.method == 'POST':
        # Check if AJAX request
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            data = json.loads(request.body)
            username = data.get('username')
            password = data.get('password')
        else:
            username = request.POST.get('username')
            password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            
            # Use ?next= if present and safe, else role-based redirect
            next_url = request.GET.get('next') or request.POST.get('next')
            if next_url and next_url.startswith('/') and not next_url.startswith('//'):
                redirect_url = next_url
            elif user.role == 'admin':
                redirect_url = '/bookings/admin-dashboard/'
            else:
                redirect_url = '/bookings/home/'
            
            # AJAX response
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': True,
                    'message': 'Login successful',
                    'redirect_url': redirect_url
                })
            else:
                messages.success(request, f'Welcome {user.username}!')
                return redirect(redirect_url)
        else:
            error_msg = 'Invalid username or password'
            
            # AJAX response
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': False,
                    'message': error_msg
                })
            else:
                messages.error(request, error_msg)
    
    return render(request, 'accounts/login.html')


@login_required
def logout_view(request):
    """
    Logout view
    """
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('landing')
