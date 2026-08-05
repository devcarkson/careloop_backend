from django.contrib import admin
from customers.models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'phone', 'date_of_birth', 'date_registered']
    list_filter = ['date_registered']
    search_fields = ['full_name', 'email', 'phone']
    ordering = ['-date_registered']