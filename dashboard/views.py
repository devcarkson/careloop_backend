from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from dashboard.serializers import DashboardStatsSerializer, ChartDataSerializer


class DashboardStatsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        from customers.models import Customer
        from birthdays.models import Birthday
        from feedback.models import Feedback

        total_customers = Customer.objects.filter(user=user).count()
        total_registered = total_customers
        returning_customers = Customer.objects.filter(user=user).count()
        walk_ins_enquiries = 0

        return Response({
            'total_customers': total_customers,
            'total_registered': total_registered,
            'returning_customers': returning_customers,
            'walk_ins_enquiries': walk_ins_enquiries,
        })


class ChartDataView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        from datetime import datetime, timedelta
        from django.db.models import Count
        from customers.models import Customer

        user = request.user
        today = datetime.today()
        labels = []
        total_customers = []

        for i in range(5, -1, -1):
            month_date = today - timedelta(days=30 * i)
            month_name = month_date.strftime('%b')
            labels.append(month_name)

            month_start = month_date.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
            if i > 0:
                next_month = month_start.replace(day=28) + timedelta(days=4)
                month_end = next_month - timedelta(days=next_month.day)
            else:
                month_end = today

            count = Customer.objects.filter(
                user=user,
                date_registered__gte=month_start,
                date_registered__lte=month_end
            ).count()

            total_customers.append(count)

        return Response({
            'labels': labels,
            'datasets': [
                {
                    'label': 'Total Customers',
                    'data': total_customers,
                    'backgroundColor': '#B0F9FF',
                    'borderWidth': 0,
                    'borderRadius': 6,
                    'borderSkipped': False,
                },
            ],
        })