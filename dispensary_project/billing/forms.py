from django import forms
from .models import Invoice, Payment

class InvoiceForm(forms.ModelForm):
    class Meta:
        model = Invoice
        fields = ['patient', 'consultation_fee', 'drug_cost']

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['amount_paid']
        
