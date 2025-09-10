from django.contrib import admin
from .models import Staff  # <-- Make sure this line is present


@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'role')  # Use only fields that exist in your Staff model
    search_fields = ('name', 'role')
    list_filter = ('role',)
