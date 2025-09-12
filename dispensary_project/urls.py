"""
URL configuration for dispensary_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),  # Login, logout, password management
    path('register/', views.register, name='register'),      # Registration page
    path('', views.dashboard, name='dashboard'),             # System dashboard (landing page)
    path('billing/', include('billing.urls', namespace='billing')),
    path('inventory/', include('inventory.urls', namespace='inventory')),
    path('patients/', include('patients.urls', namespace='patients')),
    path('prescriptions/', include('prescriptions.urls', namespace='prescriptions')),
    path('staff/', include('staff.urls', namespace='staff')),
]
urlpatterns += [
    path('api/patients/', include('patients.api_urls')),
    path('api/billing/', include('billing.api_urls')),
    path('api/inventory/', include('inventory.api_urls')),
    path('api/prescriptions/', include('prescriptions.api_urls')),
    path('api/staff/', include('staff.api_urls')),
]