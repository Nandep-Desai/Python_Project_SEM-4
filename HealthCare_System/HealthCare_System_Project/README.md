# Healthcare Management System

A comprehensive Django-based healthcare management system that allows patients to register, book appointments with doctors, view their appointments, and manage their healthcare needs.

## Features

### Patient Features
1. **Patient Registration & Authentication**
   - User-friendly registration form with comprehensive patient information
   - Secure login/logout functionality
   - Patient profile management

2. **Appointment Management**
   - Book appointments with available doctors
   - Filter doctors by medical specialization
   - View appointment history and upcoming appointments
   - Cancel appointments (when applicable)
   - Detailed appointment view with doctor and patient information

3. **Dashboard**
   - Modern patient dashboard with appointment statistics
   - Quick access to recent and upcoming appointments
   - Easy navigation to book new appointments

### System Features
- **Responsive Design**: Modern, mobile-friendly UI using Bootstrap 5
- **Doctor Management**: Comprehensive doctor profiles with specializations
- **Admin Panel**: Full administrative control over patients, doctors, and appointments
- **Real-time Validation**: Form validation and availability checking
- **Professional UI**: Clean, healthcare-focused design with intuitive navigation

## Technology Stack

- **Backend**: Django 5.2.4
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **Database**: SQLite (default, easily configurable for PostgreSQL/MySQL)
- **Icons**: Font Awesome 6
- **Authentication**: Django's built-in authentication system

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd HealthCare_System/HealthCare_System_Project
   ```

2. **Install Django**
   ```bash
   pip install --break-system-packages django
   # OR create a virtual environment:
   # python3 -m venv healthcare_env
   # source healthcare_env/bin/activate
   # pip install django
   ```

3. **Run migrations**
   ```bash
   python3 manage.py makemigrations
   python3 manage.py migrate
   ```

4. **Create superuser (admin)**
   ```bash
   echo "from django.contrib.auth.models import User; User.objects.create_superuser('admin', 'admin@healthcare.com', 'admin123')" | python3 manage.py shell
   ```

5. **Create sample doctors**
   ```bash
   python3 create_sample_data.py
   ```

6. **Start the development server**
   ```bash
   python3 manage.py runserver
   ```

7. **Access the application**
   - Main Application: http://localhost:8000/
   - Admin Panel: http://localhost:8000/admin/

## Default Credentials

### Admin Panel
- **Username**: admin
- **Password**: admin123

### Sample Doctors (for testing)
All doctors have the password: `doctor123`
- dr_smith (Cardiology)
- dr_johnson (Dermatology)
- dr_brown (Neurology)
- dr_davis (Pediatrics)
- dr_wilson (Orthopedics)
- dr_martin (Gynecology)
- dr_garcia (General Medicine)
- dr_taylor (Psychiatry)

## Database Models

### Patient Model
- User (OneToOne with Django User)
- Phone number, date of birth, gender
- Address, emergency contact, blood group
- Timestamps for creation and updates

### Doctor Model
- User (OneToOne with Django User)
- Medical specialization and license number
- Phone number and consultation fee
- Experience years and availability status

### Appointment Model
- Patient and Doctor (Foreign Keys)
- Appointment date and time
- Symptoms and doctor's notes
- Status tracking (Pending, Confirmed, Completed, Cancelled)
- Unique constraint to prevent double booking

## URL Structure

```
/                          # Home page
/register/                 # Patient registration
/login/                    # Patient login
/logout/                   # Patient logout
/dashboard/                # Patient dashboard
/book-appointment/         # Book new appointment
/appointments/             # View all appointments
/appointments/<id>/        # View specific appointment details
/cancel-appointment/<id>/  # Cancel appointment
/get-doctors/              # AJAX endpoint for doctor filtering
/admin/                    # Django admin panel
```

## Features in Detail

### Patient Registration
- Comprehensive form with both account and medical information
- Real-time form validation
- Automatic patient profile creation

### Appointment Booking
- Interactive doctor selection by specialization
- Date and time validation (business hours only)
- Conflict detection to prevent double booking
- AJAX-powered specialization filtering

### Appointment Management
- Paginated appointment list
- Status-based styling and actions
- Detailed appointment views
- Easy cancellation for eligible appointments

### Dashboard
- Statistical overview of appointments
- Quick action buttons
- Recent activity timeline
- Responsive card-based layout

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is created for educational purposes. Feel free to use and modify as needed.

## Support

For support or questions, please create an issue in the repository or contact the development team.

---

**Note**: This is a demonstration project. For production use, additional security measures, environment configuration, and deployment considerations should be implemented.