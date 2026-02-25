from django.urls import path
from . import views

urlpatterns = [
    path('submit/', views.submit_enquiry_view, name='submit_enquiry'),
    path('my-enquiries/', views.my_enquiries_view, name='my_enquiries'),
    path('admin-enquiries/', views.admin_enquiries_view, name='admin_enquiries'),
    path('respond/<int:enquiry_id>/', views.respond_enquiry_view, name='respond_enquiry'),
]
