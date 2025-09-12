from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.db import transaction
from .models import Profile, Patient

# Form for user and profile creation during registration
class UserRegistrationForm(UserCreationForm):
    role = forms.ChoiceField(choices=Profile.ROLE_CHOICES, initial='patient')
    email = forms.EmailField(required=True)
    name = forms.CharField(required=True)
    dob = forms.DateField(required=True, widget=forms.DateInput(attrs={'type': 'date'}))
    gender = forms.ChoiceField(choices=Patient.GENDER_CHOICES, required=True)
    contact = forms.CharField(required=False)
    address = forms.CharField(required=False, widget=forms.Textarea)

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
                dob=self.cleaned_data['dob'],
                gender=self.cleaned_data['gender'],
                contact=self.cleaned_data['contact'],
                address=self.cleaned_data['address']
            )
        
        return user

# Form for managing Patient records (e.g., by a staff member)
class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['name', 'dob', 'gender', 'contact', 'address', 'medical_history']
        widgets = {
            'dob': forms.DateInput(attrs={'type': 'date'}),
            'address': forms.Textarea(attrs={'rows': 2}),
            'medical_history': forms.Textarea(attrs={'rows': 3}),
        }
