from django.urls import path
from settings_app.views import (
    BusinessProfileView,
    NotificationPreferencesView,
    SubscriptionView,
    NotificationListView,
    mark_notification_read,
    mark_all_notifications_read,
)

urlpatterns = [
    path('business/', BusinessProfileView.as_view(), name='business-profile'),
    path('notifications/', NotificationPreferencesView.as_view(), name='notification-preferences'),
    path('subscription/', SubscriptionView.as_view(), name='subscription'),
    path('notification-list/', NotificationListView.as_view(), name='notification-list'),
    path('notification-list/<int:pk>/read/', mark_notification_read, name='mark-notification-read'),
    path('notification-list/read-all/', mark_all_notifications_read, name='mark-all-notifications-read'),
]