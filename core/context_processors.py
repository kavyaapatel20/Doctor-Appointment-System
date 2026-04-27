from .models import Appointment, Message

def notifications(request):
    if request.user.is_authenticated:
        if request.user.role == 'patient' and hasattr(request.user, 'patient_profile'):
            count = Appointment.objects.filter(patient=request.user.patient_profile, status='confirmed').count()
            return {'notification_count': count, 'notification_text': f"{count} Confirmed Appts"}
        elif request.user.role == 'doctor' and hasattr(request.user, 'doctor_profile'):
            count = Appointment.objects.filter(doctor=request.user.doctor_profile, status='pending').count()
            return {'notification_count': count, 'notification_text': f"{count} Pending Appts"}
    return {'notification_count': 0, 'notification_text': "No new alerts"}
