from django.contrib import admin
from .models import Item

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'quantity', 'reorder_level', 'expiry_date', 'last_updated')
    search_fields = ('name',)
    list_filter = ('expiry_date',)
