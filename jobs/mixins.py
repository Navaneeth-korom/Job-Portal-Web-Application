from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from accounts.models import CustomUser
from .models import Job, JobApplication

class EmployerCompanyMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.role == CustomUser.UserRoles.EMPLOYER

    def get_queryset(self):
        company = self.request.user.employer_profile.company
        return Job.objects.filter(company=company)

class JobseekerJobsMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.role == CustomUser.UserRoles.JOB_SEEKER

    def get_queryset(self):
        user = self.request.user
        return JobApplication.objects.filter(applicant=user).select_related("job", "job__company").order_by("-applied_at")