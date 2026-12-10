from rest_framework import serializers
from customers.models import Customer, CustomerOrder, CheckIn, Complaint, ServiceVisit


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['id', 'full_name', 'email', 'phone', 'date_of_birth', 'date_registered', 'created_at', 'updated_at']
        read_only_fields = ['id', 'date_registered', 'created_at', 'updated_at']


class CustomerCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['full_name', 'email', 'phone', 'date_of_birth']


class CustomerUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['full_name', 'email', 'phone', 'date_of_birth']


class CustomerOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerOrder
        fields = ['id', 'customer_name', 'customer_email', 'customer_phone', 'item_description', 'amount', 'status', 'ordered_at', 'updated_at']
        read_only_fields = ['id', 'ordered_at', 'updated_at']


class CustomerOrderCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerOrder
        fields = ['customer_name', 'customer_email', 'customer_phone', 'item_description', 'amount', 'status']


class CheckInSerializer(serializers.ModelSerializer):
    class Meta:
        model = CheckIn
        fields = ['id', 'customer_name', 'customer_email', 'customer_phone', 'message', 'sent_at', 'status', 'is_read', 'related_order']
        read_only_fields = ['id', 'sent_at']


class CheckInCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = CheckIn
        fields = ['customer_name', 'customer_email', 'customer_phone', 'message', 'status', 'related_order']


class ComplaintSerializer(serializers.ModelSerializer):
    class Meta:
        model = Complaint
        fields = ['id', 'customer_name', 'customer_email', 'customer_phone', 'subject', 'description', 'status', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class ComplaintCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Complaint
        fields = ['customer_name', 'customer_email', 'customer_phone', 'subject', 'description', 'status']


class ServiceVisitSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceVisit
        fields = ['id', 'customer_name', 'customer_phone', 'service_type', 'status', 'visit_date', 'amount_charged', 'notes', 'created_at', 'updated_at']
        read_only_fields = ['id', 'visit_date', 'created_at', 'updated_at']


class ServiceVisitCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceVisit
        fields = ['customer_name', 'customer_phone', 'service_type', 'status', 'amount_charged', 'notes']
