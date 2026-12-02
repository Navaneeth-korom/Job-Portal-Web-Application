from django.shortcuts import render, redirect
from accounts.models import CustomUser
from .models import Job
from .forms import JobCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import ListView, UpdateView, DetailView, DeleteView
from .mixins import EmployerCompanyMixin
from django.db.models import Count
from django.urls import reverse_lazy

# Create your views here.

# Employer job management

@login_required
def create_job(request):
    user = request.user
    if user.role != CustomUser.UserRoles.EMPLOYER:
        return redirect("home")
    company = user.employer_profile.company
    if request.method == "POST":
        form = JobCreationForm(request.POST)
        if form.is_valid():
            job = form.save(commit= False)
            job.posted_by = user
            job.company = company
            job.save()
            messages.success(request, "New Job created")
            return redirect('home')
    else:
        form = JobCreationForm()
    return render(request, "jobs/create-job.html", {"form":form})

class EmployerJobListView(EmployerCompanyMixin, ListView):
    model = Job
    context_object_name = "jobs"
    template_name = "jobs/my-jobs.html"

class EmployerJobDetailView(EmployerCompanyMixin, DetailView):
    model = Job
    template_name = "jobs/my-job-details.html"
    context_object_name = "job"


class JobUpdateView(EmployerCompanyMixin, UpdateView):
    model = Job
    template_name = "jobs/update-job.html"
    context_object_name = "job"
    form_class = JobCreationForm
    success_url = reverse_lazy("jobs:my_jobs")

class JobDeleteView(EmployerCompanyMixin, DeleteView):
    model = Job
    template_name = "jobs/confirm-delete.html"
    context_object_name = "job"
    success_url = reverse_lazy("jobs:my_jobs")

