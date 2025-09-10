from django.contrib import admin
from .models import Patient  # Only import Patient if it exists

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'dob', 'email', 'phone')
    search_fields = ('name', 'email')
    list_filter = ('dob',)
