from rest_framework import generics, permissions
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from settings_app.models import BusinessProfile, NotificationPreferences, UserSubscription
from settings_app.serializers import (
    BusinessProfileSerializer,
    BusinessProfileCreateSerializer,
    NotificationPreferencesSerializer,
    UserSubscriptionSerializer,
)
from datetime import datetime, timezone

User = get_user_model()


class BusinessProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = BusinessProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        profile, created = BusinessProfile.objects.get_or_create(user=self.request.user)
        return profile

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return BusinessProfileCreateSerializer
        return BusinessProfileSerializer


class NotificationPreferencesView(generics.RetrieveUpdateAPIView):
    serializer_class = NotificationPreferencesSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        prefs, created = NotificationPreferences.objects.get_or_create(user=self.request.user)
        return prefs


class SubscriptionView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSubscriptionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        sub, created = UserSubscription.objects.get_or_create(user=self.request.user)
        return sub