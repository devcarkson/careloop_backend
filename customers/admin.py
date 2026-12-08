from django.contrib import admin
from customers.models import Customer, CustomerOrder, CheckIn, Complaint


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'phone', 'date_of_birth', 'date_registered']
    list_filter = ['date_registered']
    search_fields = ['full_name', 'email', 'phone']
    ordering = ['-date_registered']


@admin.register(CustomerOrder)
class CustomerOrderAdmin(admin.ModelAdmin):
    list_display = ['customer_name', 'item_description', 'amount', 'status', 'ordered_at']
    list_filter = ['status', 'ordered_at']
    search_fields = ['customer_name', 'item_description']
    ordering = ['-ordered_at']


@admin.register(CheckIn)
class CheckInAdmin(admin.ModelAdmin):
    list_display = ['customer_name', 'status', 'sent_at']
    list_filter = ['status', 'sent_at']
    search_fields = ['customer_name', 'message']
    ordering = ['-sent_at']


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ['customer_name', 'subject', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['customer_name', 'subject', 'description']
    ordering = ['-created_at']