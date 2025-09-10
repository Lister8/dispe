from django.urls import path
from . import views

urlpatterns = [
    # URL for the main list of staff members.
    path('list/', views.staff_list, name='staff_list'),
    # URL for creating a new staff member.
    path('create/', views.staff_create, name='staff_create'),
    # URL for viewing the details of a specific staff member.
    path('detail/<int:pk>/', views.staff_detail, name='staff_detail'),
    # URL for updating an existing staff member's information.
    path('update/<int:pk>/', views.staff_update, name='staff_update'),
]
