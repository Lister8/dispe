from django.contrib import admin
from .models import Invoice, Payment

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'amount', 'date', 'status')
    search_fields = ('customer',)
    list_filter = ('status', 'date')

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'invoice', 'amount', 'date')
    search_fields = ('invoice__customer',)
    list_filter = ('date',)
