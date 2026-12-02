from django.shortcuts import render, redirect, get_object_or_404
from accounts.models import CustomUser
from .models import Job, JobApplication
from .forms import JobCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import ListView, UpdateView, DetailView, DeleteView
from .mixins import EmployerCompanyMixin, JobseekerJobsMixin
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.db import IntegrityError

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


# jobseeker operations

class JobListView(ListView):
    model = Job
    template_name = "jobs/jobs-list.html"
    queryset = Job.objects.filter(is_active= True).select_related("company")
    context_object_name = "jobs"

class JobDetailView(DetailView):
    model = Job
    template_name = "jobs/job-details.html"
    queryset = Job.objects.filter(is_active= True).select_related("company")
    context_object_name = "job"

    def get_context_data(self, **kwargs):
        user = self.request.user
        context = super().get_context_data(**kwargs)
        context["has_applied"] = False
        if user.is_authenticated and user.role == CustomUser.UserRoles.JOB_SEEKER:
            context["has_applied"] = JobApplication.objects.filter(job=self.object, applicant=user).exists()
        return context
    
    

@login_required
@require_POST
def apply_job(request, slug):
    user = request.user
    if user.role != CustomUser.UserRoles.JOB_SEEKER:
        return redirect("home")
    job = get_object_or_404(Job, slug=slug, is_active=True)
    profile = user.job_seeker_profile
    if not profile.resume:
        messages.error(request, "You upload a resume in your profile to apply")
        return redirect("accounts:update_profile")

    try:
        JobApplication.objects.create(
                job = job,
                applicant = user,
                resume = profile.resume
            )
        messages.success(request, "Applied for job")
    except IntegrityError:
        messages.info(request, "you have already applied for the job.")
        return redirect("jobs:job_detail", slug=slug)
    return render(request, "jobs/apply-job.html")


class JobSeekerJobListView(JobseekerJobsMixin, ListView):
    template_name = "jobs/job-seeker-jobs-list.html"
    context_object_name = "applications"
