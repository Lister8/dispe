from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register_view'),
    path('login/', views.login_view, name='login_view'),
    path('logout/', views.logout_view, name='logout_view'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('patients/', views.patient_list_view, name='patient_list_view'),
    path('patients/create/', views.patient_create_view, name='patient_create_view'),
    path('patients/<int:pk>/', views.patient_detail_view, name='patient_detail_view'),
    path('patients/<int:pk>/update/', views.patient_update_view, name='patient_update_view'),
]
