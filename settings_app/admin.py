from django.contrib import admin
from settings_app.models import BusinessProfile, NotificationPreferences, SubscriptionPlan, UserSubscription


@admin.register(BusinessProfile)
class BusinessProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'business_name', 'industry', 'phone_number', 'email_address']
    search_fields = ['user__email', 'business_name', 'industry']


@admin.register(NotificationPreferences)
class NotificationPreferencesAdmin(admin.ModelAdmin):
    list_display = ['user', 'customer_addition_alerts', 'receive_email_notifications', 'system_updates', 'billing_reminders']


@admin.register(SubscriptionPlan)
class SubscriptionPlanAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'currency']


@admin.register(UserSubscription)
class UserSubscriptionAdmin(admin.ModelAdmin):
    list_display = ['user', 'plan', 'is_active', 'started_at', 'expires_at']
    list_filter = ['is_active', 'plan']