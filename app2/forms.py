from django import forms
from .models import Student,Doctor,Patient

class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'age', 'email', 'course']
        labels = {
            'first_name': 'First Name',
            'last_name': 'Last Name',
            'age': 'Age',
            'email': 'Email',
            'course': 'Course'
        }
        widgets = {
            'first_name': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Enter the first name'}),
            'last_name': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Enter the last name'}),
            'age': forms.NumberInput(
                attrs={'class': 'form-control', 'placeholder': 'Enter the age'}),
            'email': forms.EmailInput(
                attrs={'class': 'form-control', 'placeholder': 'Enter the email'}),
            'course':forms.Select(
                attrs={'class': 'form-control', 'placeholder': 'Enter the course'}),

        }
class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields=['first_name','last_name','age','doctor']
        labels = {
            'first_name': 'First Name',
            'last_name': 'Last Name',
            'age': 'Age',
            'doctor': 'Doctor'
        }
        widgets={
            'first_name': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Enter the first name'}
            ),
            'last_name': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Enter the last name'}

            ),
            'age': forms.NumberInput(
                attrs={'class': 'form-control', 'placeholder': 'Enter the age'}

            ),
            'doctor': forms.Select(
                attrs={'class': 'form-control', 'placeholder': 'Enter the doctor'}
            )
        }