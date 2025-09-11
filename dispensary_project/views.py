from django.shortcuts import render, redirect
from django.contrib.auth import login
from patients.models import Profile
from .forms import CustomUserCreationForm


def dashboard(request):
    return render(request, 'dashboard.html')


def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            role = form.cleaned_data['role']
            # Save role to profile
            profile, created = Profile.objects.get_or_create(user=user)
            profile.role = role
            profile.save()
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

