from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('home/', views.home_view, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('hostels/', views.hostels_list, name='hostels_list'),
    path('hostel/<int:hostel_id>/', views.hostel_details, name='hostel_details'),
    path('create_booking/<int:hostel_id>/', views.create_booking, name='create_booking'),
    path('booking_success/', views.booking_success, name='booking_success'),
    path('verification/', views.verification, name='verification'),
    path('update_profile/', views.update_profile, name='update_profile'),
]
