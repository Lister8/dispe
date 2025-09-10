from django.urls import path
from . import views

urlpatterns = [
    path('items/', views.item_list, name='item_list'),
    path('items/create/', views.item_create, name='item_create'),
    path('items/<int:pk>/', views.item_detail, name='item_detail'),
    path('stock/', views.stock_list, name='stock_list'),
    path('stock/update/<int:pk>/', views.stock_update, name='stock_update'),
]
