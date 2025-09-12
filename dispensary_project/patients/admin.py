from django.contrib import admin
from .models import Patient, Profile, Appointment

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('name', 'gender', 'dob', 'contact', 'date_registered')
    search_fields = ('name', 'contact')
    list_filter = ('gender',)

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'department', 'phone', 'hire_date')
    search_fields = ('user__username', 'role')

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'staff', 'department', 'date', 'status')
    list_filter = ('status', 'department')
    search_fields = ('patient__name', 'staff__username')
