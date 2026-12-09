from django.urls import reverse
from django.utils.translation import gettext_lazy as _


def environment_callback(request):
    """
    Callback to show environment indicator in admin.
    Returns a dict with the environment name and color.
    """
    from django.conf import settings
    if settings.DEBUG:
        return ["Development", "warning"]
    return ["Production", "success"]


def dashboard_callback(request, context):
    """
    Callback to customize the admin dashboard with stats.
    """
    from customers.models import Customer, CustomerOrder, CheckIn, Complaint
    from accounts.models import User
    from django.db.models import Count
    from datetime import datetime, timedelta

    today = datetime.today()
    week_ago = today - timedelta(days=7)
    month_ago = today - timedelta(days=30)

    context.update({
        "total_users": User.objects.count(),
        "total_customers": Customer.objects.count(),
        "total_orders": CustomerOrder.objects.count(),
        "total_checkins": CheckIn.objects.count(),
        "total_complaints": Complaint.objects.count(),
        "recent_customers": Customer.objects.filter(date_registered__gte=week_ago).count(),
        "recent_orders": CustomerOrder.objects.filter(ordered_at__gte=week_ago).count(),
        "recent_checkins": CheckIn.objects.filter(sent_at__gte=week_ago).count(),
        "pending_complaints": Complaint.objects.filter(status='pending').count(),
    })
    return context