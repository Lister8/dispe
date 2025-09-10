from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.db import transaction
from .models import Profile, Patient

# Form for user and profile creation during registration
class UserRegistrationForm(UserCreationForm):
    role = forms.ChoiceField(choices=Profile.ROLES, initial='patient')
    email = forms.EmailField(required=True)
    name = forms.CharField(required=True)
    date_of_birth = forms.DateField(required=True, widget=forms.DateInput(attrs={'type': 'date'}))

    @transaction.atomic
    def save(self):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.save()
        
        Profile.objects.create(user=user, role=self.cleaned_data['role'])

        # If the user is a patient, also create a Patient record
        if self.cleaned_data['role'] == 'patient':
            Patient.objects.create(
                user=user,
                name=self.cleaned_data['name'],
                email=self.cleaned_data['email'],
                date_of_birth=self.cleaned_data['date_of_birth']
            )
        
        return user

# Form for managing Patient records (e.g., by a staff member)
class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['name', 'email', 'date_of_birth']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'})
        }
