from django.urls import path
from settings_app.views import (
    BusinessProfileView,
    NotificationPreferencesView,
    SubscriptionView,
)

urlpatterns = [
    path('business/', BusinessProfileView.as_view(), name='business-profile'),
    path('notifications/', NotificationPreferencesView.as_view(), name='notification-preferences'),
    path('subscription/', SubscriptionView.as_view(), name='subscription'),
]