from django.contrib import admin
# Only import models that exist in inventory/models.py
from .models import Item  # Remove Stock if not defined

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description', 'quantity', 'price')
    search_fields = ('name',)
    list_filter = ('price',)
