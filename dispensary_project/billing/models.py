from django.db import models
from patients.models import Patient
from django.contrib.auth.models import User

class Invoice(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='invoices')
    issued_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='invoices_issued')
    consultation_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    drug_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    is_paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    description = models.TextField(blank=True, default='')

    def save(self, *args, **kwargs):
        self.total_amount = self.consultation_fee + self.drug_cost
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Invoice for {self.patient.name} - ${self.total_amount}"

class Payment(models.Model):
    METHOD_CHOICES = [
        ('cash', 'Cash'),
        ('card', 'Card'),
        ('insurance', 'Insurance'),
    ]
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name='payments')
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    payment_date = models.DateTimeField(auto_now_add=True)
    method = models.CharField(max_length=50, choices=METHOD_CHOICES, default='cash')  # <-- Default added

    def __str__(self):
        return f"Payment of ${self.amount_paid} for Invoice #{self.invoice.id}"
