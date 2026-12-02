from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from accounts.models import CustomUser
from .models import Job

class EmployerCompanyMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.role == CustomUser.UserRoles.EMPLOYER

    def get_queryset(self):
        company = self.request.user.employer_profile.company
        return Job.objects.filter(company=company)