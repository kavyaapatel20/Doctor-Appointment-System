from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Q
from .models import CustomUser, Doctor, Patient, Appointment, Message, Review, Notification, Payment
from .forms import PatientRegistrationForm, DoctorRegistrationForm, UserUpdateForm, PatientUpdateForm, DoctorUpdateForm
from datetime import datetime

def home(request):
    doctors = Doctor.objects.all()[:4]
    return render(request, 'core/home.html', {'doctors': doctors})

def register_patient(request):
    if request.method == 'POST':
        form = PatientRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration successful!")
            return redirect('patient_dashboard')
    else:
        form = PatientRegistrationForm()
    return render(request, 'core/register_patient.html', {'form': form})

def register_doctor(request):
    if request.method == 'POST':
        form = DoctorRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration successful! Waiting for admin approval.")
            return redirect('doctor_dashboard')
    else:
        form = DoctorRegistrationForm()
    return render(request, 'core/register_doctor.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                if user.role == 'patient':
                    return redirect('patient_dashboard')
                elif user.role == 'doctor':
                    return redirect('doctor_dashboard')
                else:
                    return redirect('/admin/')
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'core/login.html', {'form': form})

def user_logout(request):
    logout(request)
    return redirect('home')

@login_required
def patient_dashboard(request):
    if request.user.role != 'patient':
        return redirect('home')
    # Ensure patient profile exists
    patient, created = Patient.objects.get_or_create(user=request.user, defaults={'age': None, 'gender': 'other'})
    appointments = Appointment.objects.filter(patient=patient).order_by('-date', '-time')
    return render(request, 'core/patient_dashboard.html', {'appointments': appointments, 'patient': patient})

@login_required
def doctor_dashboard(request):
    if request.user.role != 'doctor':
        return redirect('home')
    # Ensure doctor profile exists
    doctor, created = Doctor.objects.get_or_create(user=request.user, defaults={'specialization': 'General Practice', 'experience_years': 0, 'consultation_fees': 0.00})
    appointments = Appointment.objects.filter(doctor=doctor).order_by('date', 'time')
    return render(request, 'core/doctor_dashboard.html', {'appointments': appointments, 'doctor': doctor})

@login_required
def edit_profile(request):
    user = request.user
    user_form = UserUpdateForm(instance=user)
    profile_form = None

    if user.role == 'patient':
        try:
            profile = user.patient_profile
        except Patient.DoesNotExist:
            profile = Patient.objects.create(user=user)
        profile_form = PatientUpdateForm(instance=profile)
    elif user.role == 'doctor':
        try:
            profile = user.doctor_profile
        except Doctor.DoesNotExist:
            profile = Doctor.objects.create(user=user, specialization='General')
        profile_form = DoctorUpdateForm(instance=profile)

    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, request.FILES, instance=user)
        if user.role == 'patient':
            profile_form = PatientUpdateForm(request.POST, instance=profile)
        elif user.role == 'doctor':
            profile_form = DoctorUpdateForm(request.POST, instance=profile)
        
        if user_form.is_valid() and (profile_form is None or profile_form.is_valid()):
            user_form.save()
            if profile_form:
                profile_form.save()
            messages.success(request, 'Your profile has been updated successfully!')
            if user.role == 'patient':
                return redirect('patient_dashboard')
            else:
                return redirect('doctor_dashboard')

    return render(request, 'core/edit_profile.html', {'user_form': user_form, 'profile_form': profile_form})

def doctor_list(request):
    query = request.GET.get('q', '')
    if query:
        doctors = Doctor.objects.filter(Q(specialization__icontains=query) | Q(user__first_name__icontains=query) | Q(user__last_name__icontains=query))
    else:
        doctors = Doctor.objects.all()
    return render(request, 'core/doctor_list.html', {'doctors': doctors, 'query': query})

def doctor_detail(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    reviews = Review.objects.filter(doctor=doctor)
    return render(request, 'core/doctor_detail.html', {'doctor': doctor, 'reviews': reviews})

@login_required
def book_appointment(request, doctor_id):
    if request.user.role != 'patient':
        messages.error(request, "Only patients can book appointments.")
        return redirect('doctor_detail', pk=doctor_id)
    
    doctor = get_object_or_404(Doctor, pk=doctor_id)
    
    # Ensure patient profile exists
    patient_profile, created = Patient.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        date_str = request.POST.get('date')
        time_str = request.POST.get('time')
        
        try:
            date_obj = datetime.strptime(date_str, "%Y-%m-%d").date()
        except (ValueError, TypeError):
            messages.error(request, "Invalid date format. Please use YYYY-MM-DD format.")
            return redirect('book_appointment', doctor_id=doctor.id)
        
        # Check if already booked
        if Appointment.objects.filter(doctor=doctor, date=date_obj, time=time_str, status__in=['pending', 'confirmed']).exists():
            messages.error(request, "Slot already booked!")
            return redirect('book_appointment', doctor_id=doctor.id)

        appointment = Appointment.objects.create(
            patient=patient_profile,
            doctor=doctor,
            date=date_obj,
            time=time_str
        )
        Payment.objects.create(
            appointment=appointment,
            amount=doctor.consultation_fees,
            status='pending'
        )
        Notification.objects.create(
            user=doctor.user,
            message=f"New appointment request from {request.user.patient_profile} on {date_obj} at {time_str}."
        )
        messages.success(request, "Appointment booked successfully!")
        return redirect('appointment_detail', pk=appointment.id)
    
    return render(request, 'core/book_appointment.html', {'doctor': doctor})

@login_required
def appointment_list(request):
    if request.user.role == 'patient':
        patient, created = Patient.objects.get_or_create(user=request.user, defaults={'age': None, 'gender': 'other'})
        appointments = Appointment.objects.filter(patient=patient).order_by('-date', '-time')
    elif request.user.role == 'doctor':
        doctor, created = Doctor.objects.get_or_create(user=request.user, defaults={'specialization': 'General Practice', 'experience_years': 0, 'consultation_fees': 0.00})
        appointments = Appointment.objects.filter(doctor=doctor).order_by('-date', '-time')
    else:
        appointments = []
    return render(request, 'core/appointment_list.html', {'appointments': appointments})

@login_required
def appointment_detail(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    # Status Update from Doctor
    if request.method == 'POST' and request.user.role == 'doctor':
        new_status = request.POST.get('status')
        if new_status in dict(Appointment.STATUS_CHOICES):
            appointment.status = new_status
            appointment.save()
            Notification.objects.create(
                user=appointment.patient.user,
                message=f"Your appointment with Dr. {appointment.doctor.user.get_full_name()} on {appointment.date} has been {new_status}."
            )
            messages.success(request, f"✅ Appointment status updated to '{new_status.title()}' successfully! The patient has been notified.")
            # Redirect to dashboard to show the change immediately
            return redirect('doctor_dashboard')
            
    payment = getattr(appointment, 'payment', None)
    return render(request, 'core/appointment_detail.html', {'appointment': appointment, 'payment': payment})

@login_required
def chat_list(request):
    if request.user.role == 'patient':
        # Show only doctors with whom the patient has appointments
        appointment_doctor_ids = Appointment.objects.filter(
            patient=request.user.patient_profile,
            status__in=['pending', 'confirmed', 'completed']
        ).values_list('doctor__user_id', flat=True).distinct()
        users = CustomUser.objects.filter(id__in=appointment_doctor_ids, role='doctor')
    elif request.user.role == 'doctor':
        # Show only patients with whom the doctor has appointments
        appointment_patient_ids = Appointment.objects.filter(
            doctor=request.user.doctor_profile,
            status__in=['pending', 'confirmed', 'completed']
        ).values_list('patient__user_id', flat=True).distinct()
        users = CustomUser.objects.filter(id__in=appointment_patient_ids, role='patient')
    else:
        users = CustomUser.objects.exclude(id=request.user.id)
    return render(request, 'core/chat_list.html', {'users': users})

@login_required
def chat_view(request, user_id):
    other_user = get_object_or_404(CustomUser, id=user_id)
    messages_list = Message.objects.filter(
        Q(sender=request.user, receiver=other_user) | 
        Q(sender=other_user, receiver=request.user)
    ).order_by('timestamp')
    
    if request.method == 'POST':
        content = request.POST.get('content')
        if content:
            Message.objects.create(sender=request.user, receiver=other_user, content=content)
            Notification.objects.create(
                user=other_user,
                message=f"New message from {request.user.get_full_name() or request.user.username}"
            )
            return redirect('chat_view', user_id=other_user.id)
            
    return render(request, 'core/chat_view.html', {'other_user': other_user, 'messages': messages_list})

@login_required
def pay_appointment(request, appointment_id):
    if request.user.role != 'patient':
        messages.error(request, "Only patients can make payments.")
        return redirect('home')
    
    patient, created = Patient.objects.get_or_create(user=request.user, defaults={'age': None, 'gender': 'other'})
    appointment = get_object_or_404(Appointment, pk=appointment_id, patient=patient)
    
    # ensure payment exists (backward compatibility if missing)
    payment, created = Payment.objects.get_or_create(
        appointment=appointment,
        defaults={'amount': appointment.doctor.consultation_fees, 'status': 'pending'}
    )
    
    if request.method == 'POST':
        payment.status = 'success'
        payment.transaction_id = f"TXN-{payment.id}-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        payment.save()
        messages.success(request, f"Payment of ₹{payment.amount} successful!")
        return redirect('appointment_detail', pk=appointment.id)
        
    return render(request, 'core/payment.html', {'appointment': appointment, 'payment': payment})

@login_required
def notifications_view(request):
    notifications = request.user.notifications.all().order_by('-created_at')
    # Mark unread notifications as read
    request.user.notifications.filter(is_read=False).update(is_read=True)
    return render(request, 'core/notifications.html', {'notifications': notifications})

@login_required
def add_review(request, doctor_id):
    if request.user.role != 'patient':
        messages.error(request, "Only patients can submit reviews.")
        return redirect('doctor_detail', pk=doctor_id)
    
    patient, created = Patient.objects.get_or_create(user=request.user, defaults={'age': None, 'gender': 'other'})
    doctor = get_object_or_404(Doctor, pk=doctor_id)
    
    if request.method == 'POST':
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')
        
        if rating:
            Review.objects.create(
                doctor=doctor,
                patient=patient,
                rating=int(rating),
                comment=comment
            )
            messages.success(request, "Your review has been submitted successfully.")
            
    return redirect('doctor_detail', pk=doctor_id)

@login_required
def delete_account(request):
    if request.method == 'POST':
        user = request.user
        logout(request)
        user.delete()
        messages.success(request, "Your account has been permanently deleted.")
        return redirect('home')
    return redirect('home')
