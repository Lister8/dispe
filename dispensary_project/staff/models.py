from django.db import models

class Staff(models.Model):
    # The staff member's name.
    name = models.CharField(max_length=200)
    # The role of the staff member (e.g., Doctor, Pharmacist, Admin).
    role = models.CharField(max_length=100)
    # The department the staff member belongs to.
    department = models.CharField(max_length=100)
    # Contact information for the staff member.
    contact = models.CharField(max_length=200)

    def __str__(self):
        return self.name
