from django.contrib import admin
from .models import Patient

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')  # Only include fields that exist
    search_fields = ('name',)
    list_filter = ()
