from django.urls import path
from . import views
from django.contrib.auth.views import LoginView, LogoutView

app_name = "accounts"
urlpatterns = [
    path('register/job-seeker/', views.register_job_seeker, name="register_job_seeker"),
    path('register/employer/', views.register_employer, name="register_employer"),
    path('login/', LoginView.as_view(template_name="accounts/login.html"), name="login"),
    path('logout/', LogoutView.as_view(), name="logout"),

    path('profile/', views.view_profile, name="profile"),
    path('profile/update/', views.update_profile, name="update_profile"),
]
