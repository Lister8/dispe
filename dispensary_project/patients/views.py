from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import UserRegistrationForm, PatientForm
from .models import Patient, Profile
from django.contrib.auth.forms import UserCreationForm
from patients.forms import PatientForm

def register_view(request):
    """Handles new user registration and profile creation."""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Auto-login the user after registration
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserRegistrationForm()
    return render(request, 'patients/templates/register.html', {'form': form})

def login_view(request):
    """Handles user login and redirects to the appropriate dashboard."""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()

    return render(request, '/login.html', {'form': form})

@login_required
def logout_view(request):
    """Logs out the user."""
    logout(request)
    return redirect('login_view')

@login_required
def dashboard_view(request):
    """Renders the appropriate dashboard based on the user's role."""
    role = request.user.profile.role
    context = {'role': role}
    
    # Logic to fetch data for the dashboard based on role
    if role == 'patient':
        # Patient specific data
        pass
    elif role in ['doctor', 'pharmacist', 'admin']:
        # Staff specific data
        context['patients'] = Patient.objects.all()

    return render(request, 'dashboard.html', context)

@login_required
def patient_list_view(request):
    """Displays a list of all patients."""
    patients = Patient.objects.all()
    return render(request, 'patients/templates/patient_list.html', {'patients': patients})

@login_required
def patient_create_view(request):
    """Handles the creation of a new patient record."""
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('patients/templates/patient_list.html')
    else:
        form = PatientForm()
    return render(request, 'patients/templates/patient_create.html', {'form': form})

@login_required
def patient_detail_view(request, pk):
    """Displays the details of a single patient."""
    patient = get_object_or_404(Patient, pk=pk)
    return render(request, 'patients/templates/patient_detail.html', {'patient': patient})

@login_required
def patient_update_view(request, pk):
    """Handles updating an existing patient record."""
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            return redirect('patients/templates/patient_detail.html', pk=patient.pk)
    else:
        form = PatientForm(instance=patient)
    return render(request, 'patients/templates/patient_update.html', {'form': form})

def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'templates/patient_list.html', {'patients': patients})

def patient_detail(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    return render(request, 'patients/templates/patient_detail.html', {'patient': patient})

def patient_create(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('patients/templates/patient_list.html')
    else:
        form = PatientForm()
    return render(request, 'patients/templates/patient_create.html', {'form': form})

def patient_update(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            return redirect('patients/templates/patient_detail.html', pk=pk)
    else:
        form = PatientForm(instance=patient)
    return render(request, 'patients/templates/patient_update.html', {'form': form, 'patient': patient})
