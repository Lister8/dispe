from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Invoice, Payment
from .forms import InvoiceForm, PaymentForm
from patients.models import Patient

def is_staff(user):
    """
    Checks if the user has a staff role (admin or pharmacist).
    """
    return user.is_authenticated and (user.profile.role == 'admin' or user.profile.role == 'pharmacist')

@login_required
@user_passes_test(is_staff)
def invoice_list(request):
    """
    Renders a list of all invoices, sorted by creation date.
    """
    invoices = Invoice.objects.all().order_by('-created_at')
    return render(request, 'billing/invoice_list.html', {'invoices': invoices})

@login_required
@user_passes_test(is_staff)
def invoice_create(request):
    """
    Handles the creation of a new invoice. Renders the form on a GET request
    and processes the form on a POST request.
    """
    if request.method == 'POST':
        form = InvoiceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Invoice successfully created.')
            return redirect('invoice_list')
    else:
        form = InvoiceForm()
    return render(request, 'billing/invoice_create.html', {'form': form})

@login_required
@user_passes_test(is_staff)
def invoice_detail(request, pk):
    """
    Displays the details of a single invoice and handles the processing of payments
    for that invoice.
    """
    invoice = get_object_or_404(Invoice, pk=pk)
    payments = invoice.payments.all()
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.invoice = invoice
            payment.save()
            # Update the invoice status if the full amount is paid
            if invoice.total_amount <= sum(p.amount_paid for p in payments) + payment.amount_paid:
                invoice.is_paid = True
                invoice.save()
            messages.success(request, 'Payment successfully processed.')
            return redirect('invoice_detail', pk=invoice.pk)
    else:
        form = PaymentForm()
    return render(request, 'billing/invoice_detail.html', {'invoice': invoice, 'payments': payments, 'form': form})

@login_required
@user_passes_test(is_staff)
def payment_list(request):
    """
    Renders a list of all payments, sorted by date.
    """
    payments = Payment.objects.all().order_by('-payment_date')
    return render(request, 'billing/payment_list.html', {'payments': payments})

@login_required
@user_passes_test(is_staff)
def payment_detail(request, pk):
    """
    Displays the details of a single payment.
    """
    payment = get_object_or_404(Payment, pk=pk)
    return render(request, 'billing/payment_detail.html', {'payment': payment})
