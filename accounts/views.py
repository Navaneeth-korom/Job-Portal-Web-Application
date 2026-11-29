from django.shortcuts import render, redirect
from .forms import JobSeekerRegistrationForm, EmployerRegistrationForm, JobSeekerProfileUpdateForm, CustomUserUpdateForm
from django.contrib.auth import login
from django.db import transaction
from companies.models import Company
from .models import EmployerProfile, CustomUser
from django.contrib.auth.decorators import login_required

# Create your views here.

def register_job_seeker(request):
    if request.method == "POST":
        form = JobSeekerRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = JobSeekerRegistrationForm()
    return render(request, "accounts/register-job-seeker.html", {"form":form})

def register_employer(request):
    if request.method == "POST":
        form = EmployerRegistrationForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                user = form.save()
                company_name = form.cleaned_data["company_name"].strip()
                industry = form.cleaned_data["industry"]

                company, _ = Company.objects.get_or_create(
                    name = company_name,
                    industry =  industry
                )

                EmployerProfile.objects.create(
                    user= user,
                    company = company
                )
            login(request, user)
            return redirect("home")
    else:
        form = EmployerRegistrationForm()
    return render(request, "accounts/register-employer.html", {"form":form})


@login_required
def view_profile(request):
    profile = None
    user = request.user
    if user.role == CustomUser.UserRoles.JOB_SEEKER:
        profile = request.user.job_seeker_profile
    elif user.role == CustomUser.UserRoles.EMPLOYER:
        profile = request.user.employer_profile
    return render(request, "accounts/profile.html", {"profile":profile})

@login_required
def update_profile(request):
    user = request.user
    if request.user.role == CustomUser.UserRoles.JOB_SEEKER:
        user_form = CustomUserUpdateForm(request.POST, instance=user)
        profile_form = JobSeekerProfileUpdateForm(request.POST, request.FILES ,instance=user.job_seeker_profile)

        if request.method == "POST":
            if user_form.is_valid() and profile_form.is_valid():
                with transaction.atomic():
                    user_form.save()
                    profile_form.save()
                return redirect("accounts:profile")
        else:
            user_form = CustomUserUpdateForm(instance=user)
            profile_form = JobSeekerProfileUpdateForm(instance=user.job_seeker_profile)

    elif request.user.role == CustomUser.UserRoles.EMPLOYER:
        user_form = CustomUserUpdateForm(request.POST, instance=user)
        profile_form = None
        if request.method == "POST":
            if user_form.is_valid():
                user_form.save()
                return redirect("accounts:profile")
        else:
            user_form = CustomUserUpdateForm(instance=user)
    return render(request, "accounts/profile-update.html", {"user_form":user_form, "profile_form":profile_form})



    

