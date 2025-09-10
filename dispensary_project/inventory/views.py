from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Item
from .forms import ItemForm

def is_staff_or_admin(user):
    """
    Check if the user has a staff or admin role.
    This function is used for authentication and authorization.
    """
    return user.is_authenticated and user.profile.role in ['admin', 'pharmacist']

@login_required
@user_passes_test(is_staff_or_admin)
def item_list(request):
    """Displays a list of all inventory items."""
    items = Item.objects.all().order_by('name')
    return render(request, 'inventory/item_list.html', {'items': items})

@login_required
@user_passes_test(is_staff_or_admin)
def item_detail(request, pk):
    """Displays the details of a single inventory item."""
    item = get_object_or_404(Item, pk=pk)
    return render(request, 'inventory/item_detail.html', {'item': item})

@login_required
@user_passes_test(is_staff_or_admin)
def item_create(request):
    """Handles the creation of a new inventory item."""
    if request.method == 'POST':
        form = ItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('item_list')
    else:
        form = ItemForm()
    return render(request, 'inventory/item_create.html', {'form': form})

@login_required
@user_passes_test(is_staff_or_admin)
def item_update(request, pk):
    """Handles the updating of an existing inventory item."""
    item = get_object_or_404(Item, pk=pk)
    if request.method == 'POST':
        form = ItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('item_detail', pk=item.pk)
    else:
        form = ItemForm(instance=item)
    return render(request, 'inventory/item_update.html', {'form': form})

@login_required
@user_passes_test(is_staff_or_admin)
def item_delete(request, pk):
    """Handles the deletion of an inventory item."""
    item = get_object_or_404(Item, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('item_list')
    return render(request, 'inventory/item_delete.html', {'item': item})
