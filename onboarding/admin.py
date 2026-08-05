from django.contrib import admin
from onboarding.models import OnboardingStep, UserProfile


@admin.register(OnboardingStep)
class OnboardingStepAdmin(admin.ModelAdmin):
    list_display = ['user', 'step', 'completed', 'completed_at']
    list_filter = ['step', 'completed']
    search_fields = ['user__email']


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'date_of_birth', 'business_name', 'industry']
    search_fields = ['user__email', 'business_name', 'industry']