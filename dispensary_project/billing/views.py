from django.shortcuts import render, get_object_or_404, redirect
from .models import Invoice, Payment
from .forms import InvoiceForm, PaymentForm

def invoice_list(request):
    invoices = Invoice.objects.all()
    return render(request, 'billing/invoice_list.html', {'invoices': invoices})

def invoice_detail(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    return render(request, 'billing/invoice_detail.html', {'invoice': invoice})

def invoice_create(request):
    if request.method == 'POST':
        form = InvoiceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('invoice_list')
    else:
        form = InvoiceForm()
    return render(request, 'billing/invoice_create.html', {'form': form})

def payment_list(request):
    payments = Payment.objects.all()
    return render(request, 'billing/payment_list.html', {'payments': payments})

def payment_detail(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    return render(request, 'billing/payment_detail.html', {'payment': payment})
