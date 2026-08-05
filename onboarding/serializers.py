from rest_framework import serializers
from django.contrib.auth import get_user_model
from onboarding.models import OnboardingStep, UserProfile

User = get_user_model()


class OnboardingStepSerializer(serializers.ModelSerializer):
    class Meta:
        model = OnboardingStep
        fields = ['step', 'completed', 'completed_at']
        read_only_fields = ['completed_at']


class OnboardingStatusSerializer(serializers.Serializer):
    profile_complete = serializers.BooleanField()
    business_complete = serializers.BooleanField()
    overall_complete = serializers.BooleanField()


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name', 'phone', 'date_of_birth', 'avatar']


class CompleteProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['date_of_birth', 'avatar', 'business_name', 'industry', 'business_size', 'cac_number', 'tin']


class OnboardingWelcomeSerializer(serializers.Serializer):
    pass