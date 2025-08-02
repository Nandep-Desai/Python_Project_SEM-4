#!/usr/bin/env python3
import os
import sys
import django

# Add the project directory to the Python path
sys.path.append('/workspace/HealthCare_System/HealthCare_System_Project')

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'HealthCare_System.settings')
django.setup()

from django.contrib.auth.models import User
from Patient.models import Doctor

def create_sample_doctors():
    """Create sample doctors for the healthcare system"""
    
    doctors_data = [
        {
            'username': 'dr_smith',
            'first_name': 'John',
            'last_name': 'Smith',
            'email': 'john.smith@healthcare.com',
            'specialization': 'CARDIOLOGY',
            'license_number': 'MD001234',
            'phone_number': '+1234567890',
            'consultation_fee': 150.00,
            'experience_years': 15,
        },
        {
            'username': 'dr_johnson',
            'first_name': 'Emily',
            'last_name': 'Johnson',
            'email': 'emily.johnson@healthcare.com',
            'specialization': 'DERMATOLOGY',
            'license_number': 'MD002345',
            'phone_number': '+1234567891',
            'consultation_fee': 120.00,
            'experience_years': 10,
        },
        {
            'username': 'dr_brown',
            'first_name': 'Michael',
            'last_name': 'Brown',
            'email': 'michael.brown@healthcare.com',
            'specialization': 'NEUROLOGY',
            'license_number': 'MD003456',
            'phone_number': '+1234567892',
            'consultation_fee': 200.00,
            'experience_years': 20,
        },
        {
            'username': 'dr_davis',
            'first_name': 'Sarah',
            'last_name': 'Davis',
            'email': 'sarah.davis@healthcare.com',
            'specialization': 'PEDIATRICS',
            'license_number': 'MD004567',
            'phone_number': '+1234567893',
            'consultation_fee': 100.00,
            'experience_years': 8,
        },
        {
            'username': 'dr_wilson',
            'first_name': 'David',
            'last_name': 'Wilson',
            'email': 'david.wilson@healthcare.com',
            'specialization': 'ORTHOPEDICS',
            'license_number': 'MD005678',
            'phone_number': '+1234567894',
            'consultation_fee': 180.00,
            'experience_years': 12,
        },
        {
            'username': 'dr_martin',
            'first_name': 'Lisa',
            'last_name': 'Martin',
            'email': 'lisa.martin@healthcare.com',
            'specialization': 'GYNECOLOGY',
            'license_number': 'MD006789',
            'phone_number': '+1234567895',
            'consultation_fee': 140.00,
            'experience_years': 14,
        },
        {
            'username': 'dr_garcia',
            'first_name': 'Carlos',
            'last_name': 'Garcia',
            'email': 'carlos.garcia@healthcare.com',
            'specialization': 'GENERAL',
            'license_number': 'MD007890',
            'phone_number': '+1234567896',
            'consultation_fee': 80.00,
            'experience_years': 6,
        },
        {
            'username': 'dr_taylor',
            'first_name': 'Jennifer',
            'last_name': 'Taylor',
            'email': 'jennifer.taylor@healthcare.com',
            'specialization': 'PSYCHIATRY',
            'license_number': 'MD008901',
            'phone_number': '+1234567897',
            'consultation_fee': 160.00,
            'experience_years': 11,
        }
    ]
    
    for doctor_data in doctors_data:
        # Create user if it doesn't exist
        username = doctor_data['username']
        if not User.objects.filter(username=username).exists():
            user = User.objects.create_user(
                username=username,
                first_name=doctor_data['first_name'],
                last_name=doctor_data['last_name'],
                email=doctor_data['email'],
                password='doctor123'  # Default password for all doctors
            )
            
            # Create doctor profile
            Doctor.objects.create(
                user=user,
                specialization=doctor_data['specialization'],
                license_number=doctor_data['license_number'],
                phone_number=doctor_data['phone_number'],
                consultation_fee=doctor_data['consultation_fee'],
                experience_years=doctor_data['experience_years'],
                is_available=True
            )
            
            print(f"Created doctor: Dr. {doctor_data['first_name']} {doctor_data['last_name']} ({doctor_data['specialization']})")
        else:
            print(f"Doctor {username} already exists, skipping...")

if __name__ == '__main__':
    print("Creating sample doctors...")
    create_sample_doctors()
    print("Sample doctors created successfully!")
    print("\nYou can now:")
    print("1. Register as a patient and book appointments")
    print("2. Access admin panel at http://localhost:8000/admin/ (username: admin, password: admin123)")
    print("3. Start the development server with: python3 manage.py runserver")