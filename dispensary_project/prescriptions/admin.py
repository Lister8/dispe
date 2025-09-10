from django.contrib import admin
from .models import Prescription

@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'status')  # Only include fields that exist
    search_fields = ('patient__name',)
    list_filter = ('status',)
