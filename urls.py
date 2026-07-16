"""
URL configuration for hospital_appointment_system project.

The root urls.py includes the URL configuration of every application,
as required by Task 5 of the lab activity.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('patients/', include('patients.urls')),
    path('appointments/', include('appointments.urls')),
]
