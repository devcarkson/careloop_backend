from rest_framework import generics, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from birthdays.models import Birthday
from birthdays.serializers import BirthdaySerializer, BirthdayCreateSerializer, BirthdayUpdateSerializer

User = get_user_model()

MONTH_MAP = {
    '01': 'January', '02': 'February', '03': 'March', '04': 'April',
    '05': 'May', '06': 'June', '07': 'July', '08': 'August',
    '09': 'September', '10': 'October', '11': 'November', '12': 'December',
}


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


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def sync_birthdays_from_customers(request):
    from customers.models import Customer
    from django.db import IntegrityError

    try:
        customers = Customer.objects.filter(
            user=request.user
        ).exclude(
            date_of_birth__isnull=True
        ).exclude(
            date_of_birth=''
        )

        synced = []
        for customer in customers:
            parts = customer.date_of_birth.split('-')
            if len(parts) != 2:
                continue
            month_num = parts[0]
            try:
                day = int(parts[1])
            except ValueError:
                continue
            month_name = MONTH_MAP.get(month_num)
            if not month_name or not (1 <= day <= 31):
                continue
            birthday, created = Birthday.objects.update_or_create(
                user=request.user,
                name=customer.full_name,
                month=month_name,
                day=day,
            )
            synced.append(birthday)

        serializer = BirthdaySerializer(synced, many=True)
        return Response(serializer.data)
    except Exception as e:
        return Response({'detail': str(e)}, status=500)