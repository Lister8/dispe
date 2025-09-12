from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect, get_object_or_404

from .forms import StaffForm
from .models import Staff


def is_admin(user):
    """
    Checks if the user has the 'admin' role.
    This helper function is used by the user_passes_test decorator.
    """
    return user.is_authenticated and user.profile.role == 'admin'


@login_required
@user_passes_test(is_admin)
def staff_list(request):
    """
    Renders a list of all staff members, ordered by name.
    Only accessible by users with the 'admin' role.
    """
    staff_members = Staff.objects.all().order_by('name')
    return render(request, 'staff/staff_list.html', {'staff_members': staff_members})


@login_required
@user_passes_test(is_admin)
def staff_create(request):
    """
    Handles the creation of new staff records.
    The view renders a blank form on GET and processes form data on POST.
    """
    if request.method == 'POST':
        form = StaffForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Staff member successfully added.')
            return redirect('staff_list')
    else:
        form = StaffForm()
    return render(request, 'staff/staff_create.html', {'form': form})


@login_required
@user_passes_test(is_admin)
def staff_detail(request, pk):
    """
    Displays the details of a single staff member.
    """
    staff_member = get_object_or_404(Staff, pk=pk)
    return render(request, 'staff/staff_detail.html', {'staff_member': staff_member})


@login_required
@user_passes_test(is_admin)
def staff_update(request, pk):
    """
    Handles the updating of an existing staff record.
    Pre-populates the form with the current staff member's data.
    """
    staff_member = get_object_or_404(Staff, pk=pk)
    if request.method == 'POST':
        form = StaffForm(request.POST, instance=staff_member)
        if form.is_valid():
            form.save()
            messages.success(request, 'Staff member successfully updated.')
            return redirect('staff_list')
    else:
        form = StaffForm(instance=staff_member)
    return render(request, 'staff/staff_update.html', {'form': form})


def staff_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard_analytics')  # or your desired page
        else:
            messages.error(request, "Invalid credentials")
    return render(request, 'registration/login.html')


@login_required('doctor', 'nurse', 'admin')
def dashboard_analytics(request):
    # Any logged-in user can access
    return render(request, 'dashboard_analytics.html')


@role_required('doctor')
def doctor_dashboard(request):
    # Only doctors can access
    return render(request, 'staff/doctor_dashboard.html')


@role_required('nurse')
def nurse_dashboard(request):
    # Only nurses can access
    return render(request, 'staff/nurse_dashboard.html')


@user_passes_test(lambda u: u.is_superuser)
def admin_dashboard(request):
    # Only superusers (admin) can access
    return render(request, 'staff/admin_dashboard.html')
