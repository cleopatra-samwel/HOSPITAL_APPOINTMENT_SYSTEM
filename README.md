# Hospital Appointment System

**Group:** 3 &nbsp;|&nbsp; **Programme:** CSN &nbsp;|&nbsp; **Project Title:** Hospital Appointment System

## Description

The Hospital Appointment System is a Django-based web application that allows a hospital
to manage patients, doctors, and the appointments booked between them. Patients can be
registered with their personal details, doctors can be registered with their specialization,
and appointments link a patient to a doctor at a specific date and time with a status
(Pending, Confirmed, Completed, or Cancelled).

This project was built as part of the Django Practical Lab Activity, which covers setting
up the Django development environment, creating a project and applications, configuring
URL routing, designing the database (ERD), and testing the application through the admin
dashboard.

## Applications

This project intentionally uses **two** Django applications:

1. **`patients`** – manages the `Patient` and `Doctor` entities (registration, listing).
2. **`appointments`** – manages the `Appointment` entity, which links a `Patient` to a
   `Doctor` for a scheduled visit.

## Project Structure

```
hospital_appointment_system/
│── README.md
│── requirements.txt
│── manage.py
│── hospital_appointment_system/   # project configuration (settings, urls, wsgi, asgi)
│── patients/                      # app: Patient & Doctor models
│── appointments/                  # app: Appointment model
│── templates/                     # HTML templates for both apps
│── docs/
│   ├── ERD.pdf
│   └── group_members.pdf
```

## Setup Instructions

1. **Install Python** (3.10+ recommended) if not already installed.
2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```
3. **Activate the virtual environment:**
   ```bash
   # Windows
   venv\Scripts\activate

   # macOS / Linux
   source venv/bin/activate
   ```
4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
5. **Verify Django installation:**
   ```bash
   python -m django --version
   ```
6. **Apply migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
7. **Create a superuser account** (to access the admin dashboard):
   ```bash
   python manage.py createsuperuser
   ```
8. **Run the development server:**
   ```bash
   python manage.py runserver
   ```
9. Visit `http://127.0.0.1:8000/patients/` and `http://127.0.0.1:8000/appointments/`
   to see the test views, and `http://127.0.0.1:8000/admin/` for the admin dashboard.

## Database Design

See [`docs/ERD.pdf`](docs/ERD.pdf) for the full Entity Relationship Diagram covering the
`Doctor`, `Patient`, and `Appointment` entities, their attributes, primary keys, and the
cardinalities of the relationships between them.

## Group Members

See [`docs/group_members.pdf`](docs/group_members.pdf).

## Submission

- **Programme:** CSN
- **Group:** 3
- **Deadline:** 1st July 2026
