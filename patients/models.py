from django.db import models


class Doctor(models.Model):
    """Represents a doctor who can be booked for appointments."""

    SPECIALIZATION_CHOICES = [
        ('GEN', 'General Practitioner'),
        ('CARD', 'Cardiology'),
        ('DERM', 'Dermatology'),
        ('PED', 'Pediatrics'),
        ('ORTH', 'Orthopedics'),
        ('GYN', 'Gynecology'),
        ('NEURO', 'Neurology'),
    ]

    doctor_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    specialization = models.CharField(max_length=10, choices=SPECIALIZATION_CHOICES, default='GEN')
    phone_number = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"Dr. {self.first_name} {self.last_name} ({self.get_specialization_display()})"


class Patient(models.Model):
    """Represents a patient registered in the hospital system."""

    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
    ]

    patient_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    phone_number = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    address = models.CharField(max_length=255, blank=True)
    registered_on = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
