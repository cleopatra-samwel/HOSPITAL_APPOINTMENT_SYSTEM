from django.urls import path
from . import views

app_name = 'patients'

urlpatterns = [
    path('', views.home, name='home'),
    path('list/', views.patient_list, name='patient_list'),
    path('doctors/', views.doctor_list, name='doctor_list'),
]
