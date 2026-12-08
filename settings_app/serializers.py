from rest_framework import serializers
from django.contrib.auth import get_user_model
from settings_app.models import BusinessProfile, NotificationPreferences, SubscriptionPlan, UserSubscription, Notification

User = get_user_model()


class BusinessProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusinessProfile
        fields = ['business_name', 'industry', 'phone_number', 'email_address', 'cac_registration', 'tax_identification', 'logo']


class BusinessProfileCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusinessProfile
        fields = ['business_name', 'industry', 'phone_number', 'email_address', 'cac_registration', 'tax_identification', 'logo']


class NotificationPreferencesSerializer(serializers.ModelSerializer):
    class Meta:
        model = NotificationPreferences
        fields = ['customer_addition_alerts', 'receive_email_notifications', 'system_updates', 'billing_reminders']


class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = ['id', 'title', 'message', 'read', 'created_at']


class SubscriptionPlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubscriptionPlan
        fields = ['id', 'name', 'price', 'currency', 'features']
        read_only_fields = ['id']


class UserSubscriptionSerializer(serializers.ModelSerializer):
    plan_name = serializers.CharField(source='plan.name', read_only=True)
    plan_price = serializers.DecimalField(source='plan.price', read_only=True, max_digits=10, decimal_places=2)

    class Meta:
        model = UserSubscription
        fields = ['plan', 'plan_name', 'plan_price', 'is_active', 'started_at', 'expires_at', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']