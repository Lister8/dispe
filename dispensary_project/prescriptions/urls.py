from django.urls import path
from . import views

urlpatterns = [
    path('doctor_portal/', views.doctor_portal, name='doctor_portal'),
    path('pharmacist_portal/', views.pharmacist_portal, name='pharmacist_portal'),
    path('create/', views.prescription_create, name='prescription_create'),
    path('list/', views.prescription_list, name='prescription_list'),
    path('detail/<int:pk>/', views.prescription_detail, name='prescription_detail'),
    path('update/<int:pk>/', views.prescription_update, name='prescription_update'),
    path('dispense/<int:pk>/', views.dispense_prescription, name='dispense_prescription'),
]

