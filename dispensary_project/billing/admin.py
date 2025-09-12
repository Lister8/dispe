from django.contrib import admin
from .models import Invoice, Payment

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('patient', 'issued_by', 'total_amount', 'is_paid', 'created_at')
    list_filter = ('is_paid',)
    search_fields = ('patient__name',)

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('invoice', 'amount_paid', 'payment_date', 'method')
    list_filter = ('method',)
