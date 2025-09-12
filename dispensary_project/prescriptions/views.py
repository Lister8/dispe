from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.utils import timezone
from .models import Prescription
from .forms import PrescriptionForm
from patients.models import Patient
from inventory.models import Item as Drug

# DRF imports
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .serializers import PrescriptionSerializer

# Helper functions to check user roles for view access
def is_doctor(user):
    return user.is_authenticated and hasattr(user, 'profile') and user.profile.role == 'doctor'

def is_pharmacist(user):
    return user.is_authenticated and hasattr(user, 'profile') and user.profile.role == 'pharmacist'

# ---------------------
# Web Views
# ---------------------

@login_required
@user_passes_test(is_doctor)
def doctor_portal(request):
    """Renders the doctor's dashboard, showing a list of their prescriptions."""
    prescriptions = Prescription.objects.filter(prescribed_by=request.user).order_by('-date_prescribed')
    return render(request, 'prescriptions/doctor_portal.html', {'prescriptions': prescriptions})

@login_required
@user_passes_test(is_pharmacist)
def pharmacist_portal(request):
    """Renders the pharmacist's dashboard, showing all pending prescriptions."""
    pending_prescriptions = Prescription.objects.filter(status='pending').order_by('date_prescribed')
    return render(request, 'prescriptions/pharmacist_portal.html', {'prescriptions': pending_prescriptions})

@login_required
@user_passes_test(is_doctor)
def prescription_create(request):
    """Handles the creation of new prescriptions by doctors."""
    if request.method == 'POST':
        form = PrescriptionForm(request.POST)
        if form.is_valid():
            prescription = form.save(commit=False)
            prescription.prescribed_by = request.user
            prescription.save()
            return redirect('doctor_portal')
    else:
        form = PrescriptionForm()
    return render(request, 'prescriptions/prescription_create.html', {'form': form})

@login_required
def prescription_detail(request, pk):
    """Displays the details of a single prescription."""
    prescription = get_object_or_404(Prescription, pk=pk)
    return render(request, 'prescriptions/prescription_detail.html', {'prescription': prescription})

@login_required
@user_passes_test(is_pharmacist)
def dispense_prescription(request, pk):
    """Processes the dispensing of a prescription by a pharmacist."""
    prescription = get_object_or_404(Prescription, pk=pk)
    if request.method == 'POST' and prescription.status == 'pending':
        drug = prescription.drug
        # Check if there is enough stock before dispensing
        if drug.quantity >= prescription.quantity:
            drug.quantity -= prescription.quantity
            drug.save()
            prescription.status = 'dispensed'
            prescription.date_dispensed = timezone.now()
            prescription.save()
            return redirect('pharmacist_portal')
    # Redirect back to the portal if dispensing fails or for GET requests
    return redirect('pharmacist_portal')

@login_required
def prescription_list(request):
    """Provides a list of all prescriptions for viewing."""
    prescriptions = Prescription.objects.all().order_by('-date_prescribed')
    return render(request, 'prescriptions/prescription_list.html', {'prescriptions': prescriptions})

@login_required
@user_passes_test(is_doctor)
def prescription_update(request, pk):
    """Handles the updating of existing prescriptions by doctors."""
    prescription = get_object_or_404(Prescription, pk=pk)
    if request.method == 'POST':
        form = PrescriptionForm(request.POST, instance=prescription)
        if form.is_valid():
            form.save()
            return redirect('prescription_detail', pk=pk)
    else:
        form = PrescriptionForm(instance=prescription)
    return render(request, 'prescriptions/prescription_update.html', {'form': form, 'prescription': prescription})

# ---------------------
# API Views (DRF)
# ---------------------

class PrescriptionViewSet(viewsets.ModelViewSet):
    queryset = Prescription.objects.select_related('patient', 'drug', 'prescribed_by').all()
    serializer_class = PrescriptionSerializer

    @action(detail=True, methods=['post'])
    def dispense(self, request, pk=None):
        """API endpoint for pharmacists to dispense a prescription."""
        prescription = self.get_object()
        if prescription.status != 'pending':
            return Response({'error': 'Prescription already dispensed or canceled.'}, status=status.HTTP_400_BAD_REQUEST)
        drug = prescription.drug
        if drug.quantity < prescription.quantity:
            return Response({'error': 'Insufficient stock.'}, status=status.HTTP_400_BAD_REQUEST)
        # Dispense
        drug.quantity -= prescription.quantity
        drug.save()
        prescription.status = 'dispensed'
        prescription.date_dispensed = timezone.now()
        prescription.save()
        return Response({'status': 'Prescription dispensed.'}, status=status.HTTP_200_OK)

    @action(detail=False, methods=['get'])
    def pending(self, request):
        """API endpoint to list all pending prescriptions."""
        pending = Prescription.objects.filter(status='pending')
        serializer = self.get_serializer(pending, many=True)
        return Response(serializer.data)
