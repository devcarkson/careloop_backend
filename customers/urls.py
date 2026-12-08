from django.urls import path
from customers.views import CustomerListView, CustomerDetailView, PublicCustomerRegistrationView, public_customer_create

urlpatterns = [
    path('', CustomerListView.as_view(), name='customer-list'),
    path('<int:pk>/', CustomerDetailView.as_view(), name='customer-detail'),
    path('public/', PublicCustomerRegistrationView.as_view(), name='public-customer-form'),
    path('public/submit/', public_customer_create, name='public-customer-create'),
]