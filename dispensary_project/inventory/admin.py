from django.contrib import admin
from .models import Item, Stock

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description', 'quantity', 'price')
    search_fields = ('name',)
    list_filter = ('price',)

@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):
    list_display = ('id', 'item', 'quantity', 'updated_at')
    search_fields = ('item__name',)
    list_filter = ('updated_at',)
