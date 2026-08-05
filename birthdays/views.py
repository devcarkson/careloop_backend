from rest_framework import generics, permissions
from django.contrib.auth import get_user_model
from birthdays.models import Birthday
from birthdays.serializers import BirthdaySerializer, BirthdayCreateSerializer, BirthdayUpdateSerializer

User = get_user_model()


class BirthdayListView(generics.ListCreateAPIView):
    serializer_class = BirthdaySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Birthday.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return BirthdayCreateSerializer
        return BirthdaySerializer


class BirthdayDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = BirthdaySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Birthday.objects.filter(user=self.request.user)

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return BirthdayUpdateSerializer
        return BirthdaySerializer