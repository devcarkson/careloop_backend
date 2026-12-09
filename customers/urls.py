from django.urls import path
from customers.views import (
    CustomerListView, CustomerDetailView,
    CustomerOrderListView, CustomerOrderDetailView,
    CheckInListView, CheckInDetailView,
    ComplaintListView, ComplaintDetailView,
    PublicCustomerRegistrationView, public_customer_create,
    customer_search,
)

urlpatterns = [
    path('', CustomerListView.as_view(), name='customer-list'),
    path('<int:pk>/', CustomerDetailView.as_view(), name='customer-detail'),
    path('orders/', CustomerOrderListView.as_view(), name='order-list'),
    path('orders/<int:pk>/', CustomerOrderDetailView.as_view(), name='order-detail'),
    path('check-ins/', CheckInListView.as_view(), name='checkin-list'),
    path('check-ins/<int:pk>/', CheckInDetailView.as_view(), name='checkin-detail'),
    path('complaints/', ComplaintListView.as_view(), name='complaint-list'),
    path('complaints/<int:pk>/', ComplaintDetailView.as_view(), name='complaint-detail'),
    path('public/', PublicCustomerRegistrationView.as_view(), name='public-customer-form'),
    path('public/submit/', public_customer_create, name='public-customer-create'),
    path('search/', customer_search, name='customer-search'),
]