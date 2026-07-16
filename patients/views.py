from django.http import HttpResponse
from django.shortcuts import render
from .models import Patient, Doctor


def home(request):
    """Basic test view for Task 6 of the lab activity."""
    return HttpResponse("Hospital Appointment System")


def patient_list(request):
    """Displays the list of registered patients."""
    patients = Patient.objects.all()
    return render(request, 'patients/patient_list.html', {'patients': patients})


def doctor_list(request):
    """Displays the list of doctors."""
    doctors = Doctor.objects.all()
    return render(request, 'patients/doctor_list.html', {'doctors': doctors})
