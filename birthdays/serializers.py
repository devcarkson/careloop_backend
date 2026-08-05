from rest_framework import serializers
from birthdays.models import Birthday


class BirthdaySerializer(serializers.ModelSerializer):
    class Meta:
        model = Birthday
        fields = ['id', 'name', 'month', 'day', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class BirthdayCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Birthday
        fields = ['name', 'month', 'day']


class BirthdayUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Birthday
        fields = ['name', 'month', 'day']