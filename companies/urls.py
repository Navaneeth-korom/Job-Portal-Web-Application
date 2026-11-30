from django.urls import path
from . import views

app_name = "companies"

urlpatterns = [
    path("my-company/edit/", views.update_company_details, name="update_company"),
    path("my-company/", views.my_company, name="my_company"),
]
