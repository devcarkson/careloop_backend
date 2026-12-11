from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from django.contrib.auth import get_user_model
from django.views.generic import TemplateView
from django.db.models import Q
from customers.models import Customer, CustomerOrder, CheckIn, Complaint, ServiceVisit
from birthdays.models import Birthday
from customers.serializers import (
    CustomerSerializer, CustomerCreateSerializer, CustomerUpdateSerializer,
    CustomerOrderSerializer, CustomerOrderCreateSerializer,
    CheckInSerializer, CheckInCreateSerializer,
    ComplaintSerializer, ComplaintCreateSerializer,
    ServiceVisitSerializer, ServiceVisitCreateSerializer,
)
from accounts.models import Message

User = get_user_model()

BIRTHDAY_MONTH_MAP = {
    '01': 'January', '02': 'February', '03': 'March', '04': 'April',
    '05': 'May', '06': 'June', '07': 'July', '08': 'August',
    '09': 'September', '10': 'October', '11': 'November', '12': 'December',
}


def _sync_customer_birthday(user, customer):
    """Create or update a Birthday record from a customer's date_of_birth (MM-DD)."""
    dob = customer.date_of_birth
    if not dob:
        return
    parts = dob.split('-')
    if len(parts) != 2:
        return
    month_num = parts[0]
    try:
        day = int(parts[1])
    except ValueError:
        return
    month_name = BIRTHDAY_MONTH_MAP.get(month_num)
    if not month_name or not (1 <= day <= 31):
        return
    Birthday.objects.update_or_create(
        user=user,
        name=customer.full_name,
        month=month_name,
        day=day,
    )


class CustomerListView(generics.ListCreateAPIView):
    serializer_class = CustomerSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Customer.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        customer = serializer.save(user=self.request.user)
        _sync_customer_birthday(self.request.user, customer)


class CustomerDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = CustomerSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Customer.objects.filter(user=self.request.user)

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return CustomerUpdateSerializer
        return CustomerSerializer

    def perform_update(self, serializer):
        customer = serializer.save()
        _sync_customer_birthday(self.request.user, customer)


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def customer_search(request):
    """Search customers by name, email, or phone."""
    query = request.query_params.get('q', '').strip()
    limit = int(request.query_params.get('limit', 10))
    
    if not query:
        return Response([])
    
    customers = Customer.objects.filter(user=request.user).filter(
        Q(full_name__icontains=query) |
        Q(email__icontains=query) |
        Q(phone__icontains=query)
    )[:limit]
    
    serializer = CustomerSerializer(customers, many=True)
    return Response(serializer.data)


class CustomerOrderListView(generics.ListCreateAPIView):
    serializer_class = CustomerOrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return CustomerOrder.objects.filter(user=self.request.user)

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return CustomerOrderCreateSerializer
        return CustomerOrderSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class CustomerOrderDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = CustomerOrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return CustomerOrder.objects.filter(user=self.request.user)


class CheckInListView(generics.ListCreateAPIView):
    serializer_class = CheckInSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return CheckIn.objects.filter(user=self.request.user)

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return CheckInCreateSerializer
        return CheckInSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class CheckInDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = CheckInSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return CheckIn.objects.filter(user=self.request.user)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def mark_checkin_read(request, pk):
    try:
        checkin = CheckIn.objects.get(pk=pk, user=request.user)
    except CheckIn.DoesNotExist:
        return Response({'detail': 'Check-in not found.'}, status=404)
    checkin.is_read = True
    checkin.save()
    return Response({'detail': 'Marked as read.'})


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def mark_all_checkin_read(request):
    CheckIn.objects.filter(user=request.user, is_read=False).update(is_read=True)
    return Response({'detail': 'All marked as read.'})


class ComplaintListView(generics.ListCreateAPIView):
    serializer_class = ComplaintSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Complaint.objects.filter(user=self.request.user)

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return ComplaintCreateSerializer
        return ComplaintSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ComplaintDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = ComplaintSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Complaint.objects.filter(user=self.request.user)


class ServiceVisitListView(generics.ListCreateAPIView):
    serializer_class = ServiceVisitSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return ServiceVisit.objects.filter(user=self.request.user)

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return ServiceVisitCreateSerializer
        return ServiceVisitSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ServiceVisitDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ServiceVisitSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return ServiceVisit.objects.filter(user=self.request.user)


class PublicCustomerRegistrationView(TemplateView):
    template_name = 'public_customer_registration.html'


@api_view(['POST'])
@permission_classes([])
def public_customer_create(request):
    serializer = CustomerCreateSerializer(data=request.data)
    if serializer.is_valid():
        default_user = User.objects.filter(is_superuser=True).first()
        if not default_user:
            default_user = User.objects.first()
        serializer.save(user=default_user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PublicServiceVisitFormView(TemplateView):
    template_name = 'public_service_visit.html'


@api_view(['POST'])
@permission_classes([])
def public_service_visit_create(request):
    serializer = ServiceVisitCreateSerializer(data=request.data)
    if serializer.is_valid():
        default_user = User.objects.filter(is_superuser=True).first()
        if not default_user:
            default_user = User.objects.first()
        serializer.save(user=default_user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PublicFeedbackFormView(TemplateView):
    template_name = 'public_feedback.html'


@api_view(['POST'])
@permission_classes([])
def public_feedback_create(request):
    from feedback.models import Feedback
    from feedback.serializers import FeedbackCreateSerializer
    serializer = FeedbackCreateSerializer(data=request.data)
    if serializer.is_valid():
        default_user = User.objects.filter(is_superuser=True).first()
        if not default_user:
            default_user = User.objects.first()
        serializer.save(user=default_user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)