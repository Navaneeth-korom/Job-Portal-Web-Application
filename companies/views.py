from django.shortcuts import render, redirect
from .forms import CompanyProfileForm
from accounts.models import CustomUser
from django.contrib.auth.decorators import login_required

# Create your views here.

@login_required
def my_company(request):
    user = request.user
    if user.role != CustomUser.UserRoles.EMPLOYER:
        return redirect("home")
    company = user.employer_profile.company
    return render(request, "companies/my-company-details.html", {"company":company})


@login_required
def update_company_details(request):
    user = request.user
    if user.role != CustomUser.UserRoles.EMPLOYER:
        return redirect("home")
    company = user.employer_profile.company
    if request.method == "POST":
        form = CompanyProfileForm(request.POST, request.FILES, instance=company)
        if form.is_valid():
            form.save()
            return redirect("accounts:profile")
    else:
        form = CompanyProfileForm(instance=company)
    return render(request, "companies/company-profile_update.html", {"form": form})    
