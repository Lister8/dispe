from django.shortcuts import render, get_object_or_404, redirect
from .models import Item  # Add Stock if it exists
from .forms import ItemForm  # Add StockForm if it exists

# ITEM VIEWS

def item_list(request):
    items = Item.objects.all()
    return render(request, 'inventory/item_list.html', {'items': items})

def item_detail(request, pk):
    item = get_object_or_404(Item, pk=pk)
    return render(request, 'inventory/item_detail.html', {'item': item})

def item_create(request):
    if request.method == 'POST':
        form = ItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('item_list')
    else:
        form = ItemForm()
    return render(request, 'inventory/item_create.html', {'form': form})

def item_update(request, pk):
    # Implement your update logic here
    pass

# STOCK VIEWS (only if you have a Stock model and StockForm)

# Uncomment and adjust if you have a Stock model
# from .models import Stock
# from .forms import StockForm

def stock_list(request):
    stocks = []  # Replace with: Stock.objects.all() if Stock model exists
    return render(request, 'inventory/stock_list.html', {'stocks': stocks})

def stock_update(request, pk):
    # Replace with Stock if you have a Stock model
    # stock = get_object_or_404(Stock, pk=pk)
    stock = None  # Placeholder
    if request.method == 'POST':
        form = None  # Replace with: StockForm(request.POST, instance=stock)
        if form and form.is_valid():
            form.save()
            return redirect('stock_list')
    else:
        form = None  # Replace with: StockForm(instance=stock)
    return render(request, 'inventory/stock_update.html', {'form': form})
