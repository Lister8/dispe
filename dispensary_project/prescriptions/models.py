from django.db import models
from django.contrib.auth.models import User
from patients.models import Patient
from inventory.models import Item

class Prescription(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('dispensed', 'Dispensed'),
        ('canceled', 'Canceled'),
    )
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    drug = models.ForeignKey(Item, on_delete=models.CASCADE)
    dosage = models.CharField(max_length=100, default='1 tablet')
    quantity = models.PositiveIntegerField(default=1)
    notes = models.TextField(blank=True, default='')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    prescribed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    date_prescribed = models.DateTimeField(auto_now_add=True)
    date_dispensed = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Prescription for {self.patient.name}: {self.drug.name}"
