from django.http import HttpResponse
from django.shortcuts import render
from .models import Appointment


def home(request):
    """Basic test view for Task 6 of the lab activity."""
    return HttpResponse("Appointments Module - Hospital Appointment System")


def appointment_list(request):
    """Displays all booked appointments."""
    appointments = Appointment.objects.select_related('patient', 'doctor').all()
    return render(request, 'appointments/appointment_list.html', {'appointments': appointments})
