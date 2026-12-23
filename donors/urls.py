from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='donors/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),

    path('donor/dashboard/', views.donor_dashboard, name='donor_dashboard'),
    path('donor/profile/', views.donor_profile_form, name='donor_profile_form'),
    path('donor/toggle-availability/', views.toggle_availability, name='toggle_availability'),
    path('donor/requests/', views.incoming_requests, name='incoming_requests'),
    path('donor/requests/<int:request_id>/<str:action>/', views.respond_request, name='respond_request'),

    path('seeker/dashboard/', views.seeker_dashboard, name='seeker_dashboard'),
    path('seeker/search/', views.search_donors, name='search_donors'),
    path('seeker/request/<int:donor_id>/', views.send_request, name='send_request'),
    path('seeker/requests/', views.request_status, name='request_status'),
]
