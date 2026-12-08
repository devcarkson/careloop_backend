from rest_framework import generics, permissions, parsers
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from django.contrib.auth import get_user_model
from settings_app.models import BusinessProfile, NotificationPreferences, UserSubscription, Notification
from onboarding.models import UserProfile
from settings_app.serializers import (
    BusinessProfileSerializer,
    BusinessProfileCreateSerializer,
    NotificationPreferencesSerializer,
    UserSubscriptionSerializer,
    NotificationSerializer,
)
from datetime import datetime, timezone

User = get_user_model()


class BusinessProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = BusinessProfileSerializer
    parser_classes = [parsers.MultiPartParser, parsers.FormParser, parsers.JSONParser]
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        profile, created = BusinessProfile.objects.get_or_create(user=self.request.user)
        if created:
            try:
                user_profile = UserProfile.objects.get(user=self.request.user)
                if user_profile.business_name:
                    profile.business_name = user_profile.business_name
                if user_profile.industry:
                    profile.industry = user_profile.industry
                profile.save()
            except UserProfile.DoesNotExist:
                pass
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


class NotificationListView(generics.ListAPIView):
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def mark_notification_read(request, pk):
    try:
        notification = Notification.objects.get(pk=pk, user=request.user)
    except Notification.DoesNotExist:
        return Response({'detail': 'Notification not found.'}, status=404)
    notification.read = True
    notification.save()
    return Response({'detail': 'Marked as read.'})


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def mark_all_notifications_read(request):
    Notification.objects.filter(user=request.user, read=False).update(read=True)
    return Response({'detail': 'All marked as read.'})