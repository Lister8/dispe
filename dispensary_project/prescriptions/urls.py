from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.prescription_list, name='prescription_list'),
    path('create/', views.prescription_create, name='prescription_create'),
    path('detail/<int:pk>/', views.prescription_detail, name='prescription_detail'),
    path('update/<int:pk>/', views.prescription_update, name='prescription_update'),
]

