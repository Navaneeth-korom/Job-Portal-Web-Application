from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import CustomUser, JobSeekerProfile, EmployerProfile

@receiver(post_save, sender=CustomUser)
def create_profile(sender, instance, created, **kwargs):
    if created and instance.role == CustomUser.UserRoles.JOB_SEEKER:
        JobSeekerProfile.objects.create(user= instance)