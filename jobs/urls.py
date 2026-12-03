from django.urls import path
from . import views

app_name = "jobs"

urlpatterns = [
    path("my-jobs/", views.EmployerJobListView.as_view(), name="my_jobs"),
    path("my-jobs/create/", views.create_job, name="create_job"),
    path("my-jobs/<slug:slug>/", views.EmployerJobDetailView.as_view(), name="my_job_detail"),
    path("my-jobs/edit/<slug:slug>/", views.JobUpdateView.as_view(), name="update_my_jobs"),
    path("my-jobs/delete/<slug:slug>/", views.JobDeleteView.as_view(), name="delete_job"),
    path("applications/<int:pk>/status/", views.update_application_status, name="update_application_status"),

    path("", views.JobListView.as_view(), name="jobs_list"),
    path("details/<slug:slug>/", views.JobDetailView.as_view(), name="job_detail"),
    path("details/<slug:slug>/apply/", views.apply_job, name="apply_job"),
    path("my-applications/", views.JobSeekerJobListView.as_view(), name="my_applications"),
]
