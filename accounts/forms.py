from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, JobSeekerProfile

class JobSeekerRegistrationForm(UserCreationForm):
    first_name = forms.CharField(max_length=255, required=True)
    last_name = forms.CharField(max_length=255, required=True)
    class Meta:
        model = CustomUser
        fields = ("first_name", "last_name", "email")

    def save(self, commit = True):
        user = super().save(commit= False)
        user.role = CustomUser.UserRoles.JOB_SEEKER
        if commit:
            user.save()
        return user

class EmployerRegistrationForm(UserCreationForm):
    first_name = forms.CharField(max_length=255, required=True)
    last_name = forms.CharField(max_length=255, required=True)
    company_name = forms.CharField(max_length=255, required=True)
    industry = forms.CharField(max_length=255, required=True)

    class Meta:
        model = CustomUser
        fields = ("first_name", "last_name", "email", "company_name", "industry")

    def save(self, commit = True):
        user = super().save(commit= False)
        user.role = CustomUser.UserRoles.EMPLOYER
        if commit:
            user.save()
        return user

class CustomUserUpdateForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ("first_name", "last_name", "email")

class JobSeekerProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = JobSeekerProfile
        fields = ("resume", "skills", "experience", "bio", "location")
