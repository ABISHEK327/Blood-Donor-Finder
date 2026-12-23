from django.contrib import admin
from .models import Profile, DonorProfile, BloodRequest


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role')
    list_filter = ('role',)


@admin.register(DonorProfile)
class DonorProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'blood_group', 'location', 'phone_number', 'age', 'is_available')
    list_filter = ('blood_group', 'is_available', 'location')
    search_fields = ('name', 'location', 'phone_number')


@admin.register(BloodRequest)
class BloodRequestAdmin(admin.ModelAdmin):
    list_display = ('seeker', 'donor', 'status', 'created_at')
    list_filter = ('status',)
