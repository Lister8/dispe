from django.contrib import admin
from .models import Prescription  # Only import Prescription if it exists

@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'doctor', 'medication', 'date_issued', 'status')
    search_fields = ('patient__name', 'doctor__name', 'medication')
    list_filter = ('status', 'date_issued')
