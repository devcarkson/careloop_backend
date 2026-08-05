from django.urls import path
from onboarding.views import (
    OnboardingStatusView,
    CompleteProfileView,
    CompleteBusinessView,
    CompleteOnboardingView,
)

urlpatterns = [
    path('status/', OnboardingStatusView.as_view(), name='onboarding-status'),
    path('profile/', CompleteProfileView.as_view(), name='complete-profile'),
    path('business/', CompleteBusinessView.as_view(), name='complete-business'),
    path('complete/', CompleteOnboardingView.as_view(), name='complete-onboarding'),
]