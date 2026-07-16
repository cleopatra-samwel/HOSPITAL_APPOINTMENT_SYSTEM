from django.urls import path
from . import views

app_name = 'appointments'

urlpatterns = [
    path('', views.home, name='home'),
    path('list/', views.appointment_list, name='appointment_list'),
]
