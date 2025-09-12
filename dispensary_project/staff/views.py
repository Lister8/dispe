from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from utils.decorators import role_required, roles_required
from .forms import StaffForm
from .models import Staff, Department

# DRF imports
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .serializers import StaffSerializer, DepartmentSerializer

# --- Helper for admin check ---
def is_admin(user):
    return user.is_authenticated and hasattr(user, 'profile') and user.profile.role == 'admin'

# --- Web Views ---

@user_passes_test(is_admin)
def admin_dashboard(request):
    return render(request, 'staff/admin_dashboard.html')

def staff_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None and hasattr(user, 'profile') and user.profile.role in ['doctor', 'nurse', 'admin']:
            login(request, user)
            role = user.profile.role
            if role == 'doctor':
                return redirect('staff:doctor_dashboard')
            elif role == 'nurse':
                return redirect('staff:nurse_dashboard')
            elif role == 'admin':
                return redirect('staff:admin_dashboard')
            else:
                return redirect('dashboard')
        else:
            messages.error(request, "Invalid credentials or not authorized as staff.")
    return render(request, 'registration/login.html')

@login_required
@role_required('doctor')
def doctor_dashboard(request):
    return render(request, 'staff/doctor_dashboard.html')

@login_required
@role_required('nurse')
def nurse_dashboard(request):
    return render(request, 'staff/nurse_dashboard.html')

@login_required
@roles_required('doctor', 'nurse', 'admin')
def staff_list(request):
    staff_members = Staff.objects.select_related('department').all().order_by('name')
    return render(request, 'staff/staff_list.html', {'staff_members': staff_members})

@login_required
@user_passes_test(is_admin)
def staff_create(request):
    if request.method == 'POST':
        form = StaffForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Staff member successfully added.')
            return redirect('staff:staff_list')
    else:
        form = StaffForm()
    return render(request, 'staff/staff_create.html', {'form': form})

@login_required
@user_passes_test(is_admin)
def staff_detail(request, pk):
    staff_member = get_object_or_404(Staff, pk=pk)
    return render(request, 'staff/staff_detail.html', {'staff_member': staff_member})

@login_required
@user_passes_test(is_admin)
def staff_update(request, pk):
    staff_member = get_object_or_404(Staff, pk=pk)
    if request.method == 'POST':
        form = StaffForm(request.POST, instance=staff_member)
        if form.is_valid():
            form.save()
            messages.success(request, 'Staff member successfully updated.')
            return redirect('staff:staff_list')
    else:
        form = StaffForm(instance=staff_member)
    return render(request, 'staff/staff_update.html', {'form': form, 'staff_member': staff_member})

@login_required
@user_passes_test(is_admin)
def staff_delete(request, pk):
    staff_member = get_object_or_404(Staff, pk=pk)
    if request.method == 'POST':
        staff_member.delete()
        messages.success(request, 'Staff member deleted.')
        return redirect('staff:staff_list')
    return render(request, 'staff/staff_confirm_delete.html', {'staff_member': staff_member})

def staff_logout(request):
    logout(request)
    return redirect('login')

# --- API Views (DRF) ---

class StaffViewSet(viewsets.ModelViewSet):
    queryset = Staff.objects.select_related('department').all()
    serializer_class = StaffSerializer

    @action(detail=False, methods=['get'])
    def by_role(self, request):
        """Filter staff by role: /api/staff/by_role/?role=doctor"""
        role = request.GET.get('role')
        if role:
            staff = self.queryset.filter(role__iexact=role)
        else:
            staff = self.queryset
        serializer = self.get_serializer(staff, many=True)
        return Response(serializer.data)

class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
