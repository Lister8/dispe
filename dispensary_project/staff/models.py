from django.db import models

class Department(models.Model):
    # The department's name.
    name = models.CharField(max_length=100, unique=True, default='General')
    # A brief description of the department.
    description = models.TextField(blank=True, default='')
    # The floor where the department is located.
    floor = models.CharField(max_length=20, blank=True, default='')
    # Contact phone number for the department.
    phone = models.CharField(max_length=20, blank=True, default='')

    def __str__(self):
        return self.name

class Staff(models.Model):
    # Role choices for the staff member.
    ROLE_CHOICES = [
        ('doctor', 'Doctor'),
        ('nurse', 'Nurse'),
        ('pharmacist', 'Pharmacist'),
        ('receptionist', 'Receptionist'),
        ('admin', 'Admin'),
    ]
    # The staff member's name.
    name = models.CharField(max_length=100, default='Staff')
    # The role of the staff member (e.g., Doctor, Pharmacist, Admin).
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='admin')
    # The department the staff member belongs to.
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    # Contact information for the staff member.
    contact = models.CharField(max_length=20, blank=True, default='')

    def __str__(self):
        return f"{self.name} ({self.role})"
