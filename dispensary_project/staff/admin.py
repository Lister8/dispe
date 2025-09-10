from django.contrib import admin
from .models import Staff  # Only import Staff if it exists

@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'role', 'email', 'date_joined')
    search_fields = ('name', 'email', 'role')
    list_filter = ('role', 'date_joined')
