from django.db import models
from django.conf import settings


class OnboardingStep(models.Model):
    STEP_CHOICES = [
        ('profile', 'Profile Setup'),
        ('business', 'Business Setup'),
        ('complete', 'Complete'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='onboarding_steps')
    step = models.CharField(max_length=20, choices=STEP_CHOICES)
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['user', 'step']
        ordering = ['step']

    def __str__(self):
        return f"{self.user.email} - {self.step}"


class UserProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile')
    date_of_birth = models.DateField(null=True, blank=True)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    business_name = models.CharField(max_length=200, blank=True)
    industry = models.CharField(max_length=100, blank=True)
    business_size = models.CharField(max_length=20, blank=True)
    cac_number = models.CharField(max_length=100, blank=True)
    tin = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Profile for {self.user.email}"