from django.contrib import admin
from feedback.models import Feedback


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ['customer_name', 'service', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['customer_name', 'service', 'comment']
    ordering = ['-created_at']