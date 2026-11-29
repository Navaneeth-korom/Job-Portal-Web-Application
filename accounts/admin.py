from django.contrib import admin
from .models import CustomUser, JobSeekerProfile, EmployerProfile
from django.contrib.auth.admin import UserAdmin

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ("email", "role", "is_staff")
    ordering = ("email",)

# Layout for the "Edit User" page
    fieldsets = (
        (None, {'fields': ('email', 'password', 'role')}),
        ('Permissions', {'fields': ('is_staff', 'is_active', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )

    # Layout for the "Add User" page
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'role', 'password1', 'password2', 'is_staff', 'is_active'),
        }),
    )

@admin.register(JobSeekerProfile)
class JobSeekerAdmin(admin.ModelAdmin):
    list_display = ("user", "experience", "location",)

@admin.register(EmployerProfile)
class EmployerProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "company")
    

    

