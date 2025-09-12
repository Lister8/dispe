from django.contrib import admin
from .models import Prescription

@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ('patient', 'drug', 'dosage', 'quantity', 'status', 'prescribed_by', 'date_prescribed')
    list_filter = ('status',)
    search_fields = ('patient__name', 'drug__name')
