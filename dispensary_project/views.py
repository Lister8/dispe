from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from patients.models import Profile, Patient
from .forms import CustomUserCreationForm
from patients.forms import PatientForm

# DRF imports
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from patients.serializers import PatientSerializer, ProfileSerializer

# ---------------------
# Web Views
# ---------------------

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

@login_required
def patient_create(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Patient added successfully!")
            return redirect('patient_list')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = PatientForm()
    return render(request, 'patient_create.html', {'form': form})

@login_required
def patient_update(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            messages.success(request, "Patient updated successfully!")
            return redirect('patient_list')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = PatientForm(instance=patient)
    return render(request, 'patient_create.html', {'form': form})

@login_required
def patient_delete(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        patient.delete()
        messages.warning(request, "Patient deleted.")
        return redirect('patient_list')
    return render(request, 'patient_confirm_delete.html', {'patient': patient})

@login_required
def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'patients/patient_list.html', {'patients': patients})

# ---------------------
# API Views (DRF)
# ---------------------

class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer

class ProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer

@api_view(['GET'])
def api_dashboard(request):
    """Simple API endpoint for dashboard summary."""
    patient_count = Patient.objects.count()
    return Response({
        "message": "Welcome to the Hospital Management API Dashboard",
        "patient_count": patient_count,
    })

