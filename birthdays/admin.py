from django.contrib import admin
from birthdays.models import Birthday


@admin.register(Birthday)
class BirthdayAdmin(admin.ModelAdmin):
    list_display = ['name', 'month', 'day', 'created_at']
    list_filter = ['month']
    search_fields = ['name']
    ordering = ['month', 'day']