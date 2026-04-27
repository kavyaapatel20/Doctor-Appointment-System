from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, Patient, Doctor

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = ('username', 'email', 'first_name', 'last_name', 'phone_number', 'profile_photo', 'address')

class PatientRegistrationForm(CustomUserCreationForm):
    age = forms.IntegerField(required=False)
    gender = forms.ChoiceField(choices=[('male', 'Male'), ('female', 'Female'), ('other', 'Other')], required=False)

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'patient'
        if commit:
            user.save()
            Patient.objects.create(
                user=user,
                age=self.cleaned_data.get('age'),
                gender=self.cleaned_data.get('gender')
            )
        return user

class DoctorRegistrationForm(CustomUserCreationForm):
    specialization = forms.CharField(max_length=100)
    experience_years = forms.IntegerField()
    consultation_fees = forms.DecimalField(max_digits=10, decimal_places=2)
    clinic_details = forms.CharField(widget=forms.Textarea, required=False)

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'doctor'
        if commit:
            user.save()
            Doctor.objects.create(
                user=user,
                specialization=self.cleaned_data.get('specialization'),
                experience_years=self.cleaned_data.get('experience_years'),
                consultation_fees=self.cleaned_data.get('consultation_fees'),
                clinic_details=self.cleaned_data.get('clinic_details')
            )
        return user

class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'email', 'phone_number', 'address', 'profile_photo']

class PatientUpdateForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['age', 'gender', 'medical_history', 'emergency_contact']

class DoctorUpdateForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ['specialization', 'experience_years', 'consultation_fees', 'clinic_details', 'available_days', 'available_time_start', 'available_time_end']
