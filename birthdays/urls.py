from django.urls import path
from birthdays.views import BirthdayListView, BirthdayDetailView

urlpatterns = [
    path('', BirthdayListView.as_view(), name='birthday-list'),
    path('<int:pk>/', BirthdayDetailView.as_view(), name='birthday-detail'),
]