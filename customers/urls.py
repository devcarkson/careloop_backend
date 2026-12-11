from django.urls import path
from customers.views import (
    CustomerListView, CustomerDetailView,
    CustomerOrderListView, CustomerOrderDetailView,
    CheckInListView, CheckInDetailView,
    ComplaintListView, ComplaintDetailView,
    ServiceVisitListView, ServiceVisitDetailView,
    PublicCustomerRegistrationView, public_customer_create,
    PublicServiceVisitFormView, public_service_visit_create,
    customer_search,
    mark_checkin_read, mark_all_checkin_read,
)

urlpatterns = [
    path('', CustomerListView.as_view(), name='customer-list'),
    path('<int:pk>/', CustomerDetailView.as_view(), name='customer-detail'),
    path('orders/', CustomerOrderListView.as_view(), name='order-list'),
    path('orders/<int:pk>/', CustomerOrderDetailView.as_view(), name='order-detail'),
    path('check-ins/', CheckInListView.as_view(), name='checkin-list'),
    path('check-ins/<int:pk>/', CheckInDetailView.as_view(), name='checkin-detail'),
    path('check-ins/<int:pk>/read/', mark_checkin_read, name='mark-checkin-read'),
    path('check-ins/read-all/', mark_all_checkin_read, name='mark-all-checkin-read'),
    path('complaints/', ComplaintListView.as_view(), name='complaint-list'),
    path('complaints/<int:pk>/', ComplaintDetailView.as_view(), name='complaint-detail'),
    path('service-visits/', ServiceVisitListView.as_view(), name='servicevisit-list'),
    path('service-visits/public/', PublicServiceVisitFormView.as_view(), name='public-servicevisit-form'),
    path('service-visits/public/submit/', public_service_visit_create, name='public-servicevisit-create'),
    path('service-visits/<int:pk>/', ServiceVisitDetailView.as_view(), name='servicevisit-detail'),
    path('public/', PublicCustomerRegistrationView.as_view(), name='public-customer-form'),
    path('public/submit/', public_customer_create, name='public-customer-create'),
    path('search/', customer_search, name='customer-search'),
]
