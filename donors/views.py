from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login as auth_login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm, DonorProfileForm, SearchForm
from .models import Profile, DonorProfile, BloodRequest


def home(request):
    return render(request, 'donors/home.html')


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user, role=form.cleaned_data['role'])
            auth_login(request, user)
            return redirect('dashboard')
    else:
        form = RegisterForm()
    return render(request, 'donors/register.html', {'form': form})


@login_required
def dashboard(request):
    profile = get_object_or_404(Profile, user=request.user)
    if profile.role == 'donor':
        return redirect('donor_dashboard')
    return redirect('seeker_dashboard')


@login_required
def donor_dashboard(request):
    donor_profile = DonorProfile.objects.filter(user=request.user).first()
    return render(request, 'donors/donor_dashboard.html', {'donor_profile': donor_profile})


@login_required
def donor_profile_form(request):
    donor_profile = DonorProfile.objects.filter(user=request.user).first()
    if request.method == 'POST':
        form = DonorProfileForm(request.POST, instance=donor_profile)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            messages.success(request, 'Profile saved successfully.')
            return redirect('donor_dashboard')
    else:
        form = DonorProfileForm(instance=donor_profile)
    return render(request, 'donors/donor_profile_form.html', {'form': form})


@login_required
def toggle_availability(request):
    donor_profile = get_object_or_404(DonorProfile, user=request.user)
    donor_profile.is_available = not donor_profile.is_available
    donor_profile.save()
    return redirect('donor_dashboard')


@login_required
def incoming_requests(request):
    donor_profile = get_object_or_404(DonorProfile, user=request.user)
    requests_list = donor_profile.received_requests.all().order_by('-created_at')
    return render(request, 'donors/incoming_requests.html', {'requests_list': requests_list})


@login_required
def respond_request(request, request_id, action):
    donor_profile = get_object_or_404(DonorProfile, user=request.user)
    blood_request = get_object_or_404(BloodRequest, id=request_id, donor=donor_profile)
    if action == 'accept':
        blood_request.status = 'Accepted'
    elif action == 'reject':
        blood_request.status = 'Rejected'
    blood_request.save()
    return redirect('incoming_requests')


@login_required
def seeker_dashboard(request):
    return render(request, 'donors/seeker_dashboard.html')


@login_required
def search_donors(request):
    form = SearchForm(request.GET or None)
    donors = DonorProfile.objects.filter(is_available=True)
    if form.is_valid():
        blood_group = form.cleaned_data.get('blood_group')
        location = form.cleaned_data.get('location')
        if blood_group:
            donors = donors.filter(blood_group=blood_group)
        if location:
            donors = donors.filter(location__icontains=location)
    return render(request, 'donors/search_donors.html', {'form': form, 'donors': donors})


@login_required
def send_request(request, donor_id):
    donor_profile = get_object_or_404(DonorProfile, id=donor_id)
    if request.method == 'POST':
        message = request.POST.get('message', '')
        BloodRequest.objects.create(seeker=request.user, donor=donor_profile, message=message)
        messages.success(request, f'Request sent to {donor_profile.name}.')
        return redirect('request_status')
    return render(request, 'donors/send_request.html', {'donor_profile': donor_profile})


@login_required
def request_status(request):
    requests_list = BloodRequest.objects.filter(seeker=request.user).order_by('-created_at')
    return render(request, 'donors/request_status.html', {'requests_list': requests_list})
