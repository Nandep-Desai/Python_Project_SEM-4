from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.core.paginator import Paginator
from .models import Patient, Appointment, Doctor
from .forms import PatientRegistrationForm, AppointmentForm, PatientLoginForm
from datetime import date

# Create your views here.

def patient_home(request):
    """Home page for patients"""
    if request.user.is_authenticated:
        try:
            patient = Patient.objects.get(user=request.user)
            recent_appointments = Appointment.objects.filter(
                patient=patient
            ).order_by('-created_at')[:3]
            context = {
                'patient': patient,
                'recent_appointments': recent_appointments,
            }
            return render(request, 'patient/dashboard.html', context)
        except Patient.DoesNotExist:
            # User is authenticated but not a patient
            messages.error(request, 'Please register as a patient to access this area.')
            return redirect('patient_register')
    
    return render(request, 'patient/home.html')


def patient_register(request):
    """Patient registration view"""
    if request.method == 'POST':
        form = PatientRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Registration successful! You can now log in.')
            return redirect('patient_login')
    else:
        form = PatientRegistrationForm()
    
    return render(request, 'patient/register.html', {'form': form})


def patient_login(request):
    """Patient login view"""
    if request.method == 'POST':
        form = PatientLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                # Check if user is a patient
                try:
                    Patient.objects.get(user=user)
                    login(request, user)
                    messages.success(request, f'Welcome back, {user.first_name}!')
                    return redirect('patient_dashboard')
                except Patient.DoesNotExist:
                    messages.error(request, 'This account is not registered as a patient.')
            else:
                messages.error(request, 'Invalid username or password.')
    else:
        form = PatientLoginForm()
    
    return render(request, 'patient/login.html', {'form': form})


def patient_logout(request):
    """Patient logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('patient_home')


@login_required
def patient_dashboard(request):
    """Patient dashboard view"""
    try:
        patient = Patient.objects.get(user=request.user)
        upcoming_appointments = Appointment.objects.filter(
            patient=patient,
            appointment_date__gte=date.today(),
            status__in=['PENDING', 'CONFIRMED']
        ).order_by('appointment_date', 'appointment_time')[:5]
        
        recent_appointments = Appointment.objects.filter(
            patient=patient
        ).order_by('-created_at')[:5]
        
        context = {
            'patient': patient,
            'upcoming_appointments': upcoming_appointments,
            'recent_appointments': recent_appointments,
        }
        return render(request, 'patient/dashboard.html', context)
    except Patient.DoesNotExist:
        messages.error(request, 'Patient profile not found.')
        return redirect('patient_register')


@login_required
def book_appointment(request):
    """Book appointment view"""
    try:
        patient = Patient.objects.get(user=request.user)
    except Patient.DoesNotExist:
        messages.error(request, 'Patient profile not found.')
        return redirect('patient_register')
    
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = patient
            appointment.save()
            messages.success(request, 'Appointment booked successfully!')
            return redirect('view_appointments')
    else:
        form = AppointmentForm()
    
    # Get available doctors by specialization
    specializations = Doctor.objects.filter(is_available=True).values_list(
        'specialization', flat=True
    ).distinct()
    
    context = {
        'form': form,
        'specializations': specializations,
        'patient': patient,
    }
    return render(request, 'patient/book_appointment.html', context)


@login_required
def view_appointments(request):
    """View all appointments for the patient"""
    try:
        patient = Patient.objects.get(user=request.user)
    except Patient.DoesNotExist:
        messages.error(request, 'Patient profile not found.')
        return redirect('patient_register')
    
    appointments_list = Appointment.objects.filter(patient=patient).order_by('-appointment_date', '-appointment_time')
    
    # Pagination
    paginator = Paginator(appointments_list, 10)  # Show 10 appointments per page
    page_number = request.GET.get('page')
    appointments = paginator.get_page(page_number)
    
    context = {
        'appointments': appointments,
        'patient': patient,
    }
    return render(request, 'patient/view_appointments.html', context)


@login_required
def cancel_appointment(request, appointment_id):
    """Cancel an appointment"""
    try:
        patient = Patient.objects.get(user=request.user)
        appointment = get_object_or_404(Appointment, id=appointment_id, patient=patient)
        
        if appointment.status in ['COMPLETED', 'CANCELLED']:
            messages.error(request, 'Cannot cancel this appointment.')
        elif appointment.appointment_date < date.today():
            messages.error(request, 'Cannot cancel past appointments.')
        else:
            appointment.status = 'CANCELLED'
            appointment.save()
            messages.success(request, 'Appointment cancelled successfully.')
        
    except Patient.DoesNotExist:
        messages.error(request, 'Patient profile not found.')
    
    return redirect('view_appointments')


@login_required
def get_doctors_by_specialization(request):
    """AJAX view to get doctors by specialization"""
    specialization = request.GET.get('specialization')
    if specialization:
        doctors = Doctor.objects.filter(
            specialization=specialization,
            is_available=True
        ).values('id', 'user__first_name', 'user__last_name', 'consultation_fee')
        
        doctor_list = []
        for doctor in doctors:
            doctor_list.append({
                'id': doctor['id'],
                'name': f"Dr. {doctor['user__first_name']} {doctor['user__last_name']}",
                'fee': str(doctor['consultation_fee'])
            })
        
        return JsonResponse({'doctors': doctor_list})
    
    return JsonResponse({'doctors': []})


@login_required
def appointment_detail(request, appointment_id):
    """View appointment details"""
    try:
        patient = Patient.objects.get(user=request.user)
        appointment = get_object_or_404(Appointment, id=appointment_id, patient=patient)
        
        context = {
            'appointment': appointment,
            'patient': patient,
        }
        return render(request, 'patient/appointment_detail.html', context)
    except Patient.DoesNotExist:
        messages.error(request, 'Patient profile not found.')
        return redirect('patient_register')
