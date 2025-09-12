from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Invoice, Payment
from .forms import InvoiceForm, PaymentForm

# DRF imports
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .serializers import InvoiceSerializer, PaymentSerializer

# ---------------------
# Web Views
# ---------------------

@login_required
def invoice_list(request):
    invoices = Invoice.objects.select_related('patient', 'issued_by').all()
    return render(request, 'billing/invoice_list.html', {'invoices': invoices})

@login_required
def invoice_detail(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    payments = invoice.payments.all()
    return render(request, 'billing/invoice_detail.html', {'invoice': invoice, 'payments': payments})

@login_required
def invoice_create(request):
    if request.method == 'POST':
        form = InvoiceForm(request.POST)
        if form.is_valid():
            invoice = form.save(commit=False)
            invoice.issued_by = request.user
            invoice.save()
            return redirect('billing:invoice_detail', pk=invoice.pk)
    else:
        form = InvoiceForm()
    return render(request, 'billing/invoice_create.html', {'form': form})

@login_required
def payment_create(request, invoice_pk):
    invoice = get_object_or_404(Invoice, pk=invoice_pk)
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.invoice = invoice
            payment.save()
            invoice.is_paid = True if invoice.total_amount <= sum(p.amount_paid for p in invoice.payments.all()) else False
            invoice.save()
            return redirect('billing:invoice_detail', pk=invoice.pk)
    else:
        form = PaymentForm()
    return render(request, 'billing/payment_create.html', {'form': form, 'invoice': invoice})

def payment_list(request):
    payments = Payment.objects.all()
    return render(request, 'billing/payment_list.html', {'payments': payments})

def payment_detail(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    return render(request, 'billing/payment_detail.html', {'payment': payment})

@login_required
def appointment_create(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.staff = request.user
            appointment.save()
            return redirect('billing:appointment_detail', pk=appointment.pk)
    else:
        form = AppointmentForm()
    return render(request, 'billing/appointment_create.html', {'form': form})

@login_required
def appointment_list(request):
    appointments = Appointment.objects.select_related('patient', 'staff').all()
    return render(request, 'billing/appointment_list.html', {'appointments': appointments})

@login_required
def appointment_detail(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    return render(request, 'billing/appointment_detail.html', {'appointment': appointment})

# ---------------------
# API Views (DRF)
# ---------------------

class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.select_related('patient', 'issued_by').prefetch_related('payments').all()
    serializer_class = InvoiceSerializer

    @action(detail=True, methods=['get'])
    def payments(self, request, pk=None):
        invoice = self.get_object()
        payments = invoice.payments.all()
        serializer = PaymentSerializer(payments, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def add_payment(self, request, pk=None):
        invoice = self.get_object()
        serializer = PaymentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(invoice=invoice)
            # Update invoice payment status
            total_paid = sum(p.amount_paid for p in invoice.payments.all())
            invoice.is_paid = total_paid >= invoice.total_amount
            invoice.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.select_related('invoice').all()
    serializer_class = PaymentSerializer
