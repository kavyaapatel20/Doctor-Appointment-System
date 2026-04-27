from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Patient, Doctor, Appointment, Payment, Prescription, Message, Review, Notification

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['email', 'username', 'role', 'is_staff']
    search_fields = ['email', 'username', 'first_name', 'last_name']
    fieldsets = UserAdmin.fieldsets + (
        ('Custom Info', {'fields': ('role', 'profile_photo', 'phone_number', 'address')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Custom Info', {'fields': ('email', 'role', 'profile_photo', 'phone_number', 'address')}),
    )

class PatientAdmin(admin.ModelAdmin):
    list_display = ['get_username', 'age', 'gender']
    search_fields = ['user__username', 'user__email']
    
    def get_username(self, obj):
        return obj.user.username
    get_username.short_description = 'Patient'

class DoctorAdmin(admin.ModelAdmin):
    list_display = ['get_name', 'specialization', 'is_approved', 'get_consultation_fees']
    search_fields = ['user__username', 'user__email', 'specialization']
    list_filter = ['is_approved', 'specialization']
    
    def get_name(self, obj):
        return f"Dr. {obj.user.get_full_name() or obj.user.username}"
    get_name.short_description = 'Doctor'
    
    def get_consultation_fees(self, obj):
        return f"₹{obj.consultation_fees}"
    get_consultation_fees.short_description = 'Consultation Fees'

class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['id', 'patient', 'doctor', 'date', 'time', 'status']
    search_fields = ['patient__user__username', 'doctor__user__username']
    list_filter = ['status', 'date']
    ordering = ['-date', '-time']

class PaymentAdmin(admin.ModelAdmin):
    list_display = ['id', 'appointment', 'get_amount', 'status', 'created_at']
    search_fields = ['appointment__id', 'transaction_id']
    list_filter = ['status', 'created_at']
    readonly_fields = ['transaction_id', 'created_at']
    
    def get_amount(self, obj):
        return f"₹{obj.amount}"
    get_amount.short_description = 'Amount'

class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ['id', 'appointment', 'created_at']
    search_fields = ['appointment__id']
    readonly_fields = ['created_at']

class MessageAdmin(admin.ModelAdmin):
    list_display = ['id', 'sender', 'receiver', 'timestamp']
    search_fields = ['sender__username', 'receiver__username']
    list_filter = ['timestamp']
    readonly_fields = ['timestamp']

class ReviewAdmin(admin.ModelAdmin):
    list_display = ['id', 'doctor', 'patient', 'rating', 'created_at']
    search_fields = ['doctor__user__username', 'patient__user__username']
    list_filter = ['rating', 'created_at']
    readonly_fields = ['created_at']

class NotificationAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'is_read', 'created_at']
    search_fields = ['user__username', 'message']
    list_filter = ['is_read', 'created_at']
    readonly_fields = ['created_at']

admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Patient, PatientAdmin)
admin.site.register(Doctor, DoctorAdmin)
admin.site.register(Appointment, AppointmentAdmin)
admin.site.register(Payment, PaymentAdmin)
admin.site.register(Prescription, PrescriptionAdmin)
admin.site.register(Message, MessageAdmin)
admin.site.register(Review, ReviewAdmin)
admin.site.register(Notification, NotificationAdmin)
