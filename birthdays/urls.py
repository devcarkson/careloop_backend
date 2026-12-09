from django.urls import path
from birthdays.views import BirthdayListView, BirthdayDetailView, sync_birthdays_from_customers

urlpatterns = [
    path('', BirthdayListView.as_view(), name='birthday-list'),
    path('<int:pk>/', BirthdayDetailView.as_view(), name='birthday-detail'),
    path('sync-from-customers/', sync_birthdays_from_customers, name='sync-birthdays-from-customers'),
]