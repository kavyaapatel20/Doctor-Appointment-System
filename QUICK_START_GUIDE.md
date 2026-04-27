# Medicare Doctor App - Quick Start Guide

## System Requirements
- Python 3.8 or higher
- pip (Python package manager)
- SQLite3 (included with Python)

## Installation & Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Apply Database Migrations
```bash
python manage.py migrate
```

### 3. Create a Superuser (Admin Account)
```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin account.

### 4. Run Development Server
```bash
python manage.py runserver
```

The server will start at: `http://localhost:8000/`

---

## Accessing the Application

### Regular Users
- **Home Page:** http://localhost:8000/
- **Patient Registration:** http://localhost:8000/register/patient/
- **Doctor Registration:** http://localhost:8000/register/doctor/
- **Login:** http://localhost:8000/login/

### Admin Dashboard
- **Admin Panel:** http://localhost:8000/admin/
- Use the superuser credentials created above

---

## User Roles & Features

### Patient Features
- **Dashboard** - View upcoming appointments
- **Find Doctors** - Search and browse available doctors
- **Book Appointments** - Schedule consultations
- **Make Payments** - Complete appointment payments
- **Chat** - Message doctors directly
- **Leave Reviews** - Rate and review doctors
- **View Notifications** - Track appointment updates
- **Edit Profile** - Update personal information

### Doctor Features
- **Dashboard** - Manage appointments and statistics
- **Update Availability** - Set consultation hours
- **Manage Appointments** - Confirm or cancel bookings
- **Chat with Patients** - Direct messaging
- **View Reviews** - See patient ratings and feedback
- **Edit Profile** - Update professional information
- **View Notifications** - Track new appointments

### Admin Features
- **User Management** - Manage all user accounts
- **Doctor Approval** - Approve/deny doctor registrations
- **Appointment Management** - View and manage all appointments
- **Payment Tracking** - Monitor transaction history
- **Message Monitoring** - Track communication
- **Review Management** - Manage patient reviews

---

## Testing the Application

### Test Patient Account
1. Go to http://localhost:8000/register/patient/
2. Fill in the form with test data:
   - Username: `testpatient`
   - Email: `patient@test.com`
   - Password: `TestPass123!`
   - Age: 30
   - Gender: Male
3. Click "Create Account"

### Test Doctor Account
1. Go to http://localhost:8000/register/doctor/
2. Fill in the form with test data:
   - Username: `testdoctor`
   - Email: `doctor@test.com`
   - Password: `TestPass123!`
   - Specialization: Cardiology
   - Experience Years: 10
   - Consultation Fees: 75.00
3. Click "Submit Application"

### Test Admin Account
1. Go to http://localhost:8000/admin/
2. Login with superuser credentials
3. Navigate through models to manage data

### Book an Appointment (as Patient)
1. Login as patient
2. Click "Find Doctors" or go to `/doctors/`
3. Search for a doctor or view all
4. Click "View Profile"
5. Click "Book Appointment"
6. Select date and time
7. Complete payment

---

## Common Tasks

### Approve a Doctor (Admin Only)
1. Go to Admin Dashboard
2. Click "Doctors" under Core
3. Select a doctor
4. Check "Is Approved"
5. Click "Save"

### Send a Message
1. Login as any user
2. View your dashboard
3. Click chat icon or go to `/chat/`
4. Select a recipient
5. Type and send messages

### Leave a Review (Patient Only)
1. View a doctor's profile
2. Scroll to "Patient Reviews" section
3. Fill rating and comment
4. Click "Submit Review"

---

## Database Models

### Core Models
- **CustomUser** - Extended user with role and profile photo
- **Patient** - Patient profile with medical history
- **Doctor** - Doctor profile with specialization and fees
- **Appointment** - Appointment bookings
- **Payment** - Payment records
- **Prescription** - Doctor prescriptions
- **Message** - Chat messages
- **Review** - Doctor reviews
- **Notification** - User notifications

---

## File Structure

```
doctor app/
├── manage.py              # Django management script
├── db.sqlite3             # Database file
├── requirements.txt       # Python dependencies
├── PROJECT_GUIDE.md       # Original project guide
├── PROJECT_FIXES_SUMMARY.md # This file
│
├── medicare/              # Project settings
│   ├── settings.py        # Django configuration
│   ├── urls.py            # URL routing
│   ├── asgi.py            # ASGI configuration
│   └── wsgi.py            # WSGI configuration
│
├── core/                  # Main application
│   ├── models.py          # Database models
│   ├── views.py           # View logic
│   ├── forms.py           # Form definitions
│   ├── urls.py            # Core URL routing
│   ├── admin.py           # Admin configuration
│   ├── apps.py            # App configuration
│   ├── context_processors.py
│   ├── tests.py
│   └── migrations/        # Database migrations
│
├── templates/             # HTML templates
│   ├── base.html          # Base template with navbar
│   └── core/              # App templates
│       ├── home.html
│       ├── login.html
│       ├── register_*.html
│       ├── dashboard_*.html
│       ├── doctor_*.html
│       ├── appointment_*.html
│       ├── chat_*.html
│       ├── payment.html
│       ├── notifications.html
│       ├── edit_profile.html
│       └── password_reset*.html
│
├── static/                # Static files (CSS, JS)
├── media/                 # User uploads (profiles, etc)
└── db.sqlite3             # SQLite database
```

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'rest_framework'"
**Solution:** Run `pip install -r requirements.txt`

### Issue: "No such table: core_customuser"
**Solution:** Run `python manage.py migrate`

### Issue: Port 8000 already in use
**Solution:** Run `python manage.py runserver 8001` (or another port)

### Issue: Static files not loading
**Solution:** Run `python manage.py collectstatic` (production only)

### Issue: Profile photo not uploading
**Solution:** Ensure media folder is writable and MEDIA_ROOT is configured

---

## Production Deployment

Before deploying to production:

1. **Security:**
   - Set `DEBUG = False`
   - Generate new `SECRET_KEY`
   - Add domain to `ALLOWED_HOSTS`
   - Enable HTTPS
   - Set secure cookie settings

2. **Database:**
   - Use PostgreSQL instead of SQLite
   - Set up proper backups
   - Configure connection pooling

3. **Email:**
   - Configure SMTP for password resets
   - Set up email templates

4. **Web Server:**
   - Use Gunicorn or uWSGI
   - Set up Nginx/Apache reverse proxy
   - Configure SSL certificate

5. **Static/Media Files:**
   - Collect static files
   - Use CDN for media files
   - Set proper permissions

---

## API Endpoints (Future Use)

The project has DRF (Django REST Framework) installed for future API development:
- Uses JWT authentication
- CORS headers support enabled
- API endpoints ready to be implemented

---

## Support & Documentation

- Django Docs: https://docs.djangoproject.com/
- Bootstrap Docs: https://getbootstrap.com/docs/
- Font Awesome: https://fontawesome.com/docs/

---

## License & Credits

Created: April 20, 2026
Status: ✅ Fully Functional

Project includes:
- Django 6.0.4
- Bootstrap 5.3.0
- Font Awesome 6.0
- jQuery compatible
- Responsive Design
- Dark/Light Theme Support

---

**Ready to Use!** 🎉

The application is now fully functional and ready for testing, development, and deployment.
