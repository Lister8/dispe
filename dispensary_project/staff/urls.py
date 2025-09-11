from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.staff_list, name='staff_list'),
    path('create/', views.staff_create, name='staff_create'),
    path('detail/<int:pk>/', views.staff_detail, name='staff_detail'),
    path('update/<int:pk>/', views.staff_update, name='staff_update'),
]
