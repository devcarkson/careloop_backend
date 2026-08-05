from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import get_user_model
from onboarding.models import OnboardingStep, UserProfile
from onboarding.serializers import (
    OnboardingStepSerializer,
    OnboardingStatusSerializer,
    UserProfileSerializer,
    CompleteProfileSerializer,
)
from django.utils import timezone

User = get_user_model()


class OnboardingStatusView(generics.RetrieveAPIView):
    serializer_class = OnboardingStatusSerializer
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        profile_step = OnboardingStep.objects.filter(user=request.user, step='profile').first()
        business_step = OnboardingStep.objects.filter(user=request.user, step='business').first()
        complete_step = OnboardingStep.objects.filter(user=request.user, step='complete').first()

        profile_complete = profile_step.completed if profile_step else False
        business_complete = business_step.completed if business_step else False
        overall_complete = complete_step.completed if complete_step else False

        return Response({
            'profile_complete': profile_complete,
            'business_complete': business_complete,
            'overall_complete': overall_complete,
        })


class CompleteProfileView(generics.UpdateAPIView):
    serializer_class = CompleteProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        profile, created = UserProfile.objects.get_or_create(user=self.request.user)
        return profile

    def update(self, request, *args, **kwargs):
        profile = self.get_object()
        serializer = self.get_serializer(profile, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        profile_step, created = OnboardingStep.objects.get_or_create(user=request.user, step='profile')
        if not profile_step.completed:
            profile_step.completed = True
            profile_step.completed_at = timezone.now()
            profile_step.save()

        return Response({'detail': 'Profile completed successfully.'})


class CompleteBusinessView(generics.UpdateAPIView):
    serializer_class = CompleteProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        profile, created = UserProfile.objects.get_or_create(user=self.request.user)
        return profile

    def update(self, request, *args, **kwargs):
        profile = self.get_object()
        serializer = self.get_serializer(profile, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        business_step, created = OnboardingStep.objects.get_or_create(user=request.user, step='business')
        if not business_step.completed:
            business_step.completed = True
            business_step.completed_at = timezone.now()
            business_step.save()

        return Response({'detail': 'Business info completed successfully.'})


class CompleteOnboardingView(generics.UpdateAPIView):
    serializer_class = CompleteProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        profile, created = UserProfile.objects.get_or_create(user=self.request.user)
        return profile

    def update(self, request, *args, **kwargs):
        profile = self.get_object()
        complete_step, created = OnboardingStep.objects.get_or_create(user=request.user, step='complete')
        if not complete_step.completed:
            complete_step.completed = True
            complete_step.completed_at = timezone.now()
            complete_step.save()

        return Response({'detail': 'Onboarding complete.'})