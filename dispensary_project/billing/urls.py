from django.urls import path
from . import views

urlpatterns = [
    # URL to list all invoices.
    path('invoices/', views.invoice_list, name='invoice_list'),
    # URL to create a new invoice.
    path('invoices/create/', views.invoice_create, name='invoice_create'),
    # URL to view the details of a specific invoice and process payments.
    path('invoices/<int:pk>/', views.invoice_detail, name='invoice_detail'),
    # URL to list all payments.
    path('payments/', views.payment_list, name='payment_list'),
    # URL to view the details of a specific payment.
    path('payments/<int:pk>/', views.payment_detail, name='payment_detail'),
]
