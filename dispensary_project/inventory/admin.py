from django.contrib import admin
from .models import Item  # Remove Staff

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description', 'quantity')
    search_fields = ('name',)
    list_filter = ()
