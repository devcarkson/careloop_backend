from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from dashboard.serializers import DashboardStatsSerializer, ChartDataSerializer


class DashboardStatsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        from customers.models import Customer, CustomerOrder, CheckIn
        from django.db.models import Count
        from datetime import datetime, timedelta

        # Get all customers for this user
        customers_qs = Customer.objects.filter(user=user)
        total_customers = customers_qs.count()
        total_registered = total_customers  # All customers are registered

        # Returning customers = customers with more than 1 order (completed/delivered)
        orders_qs = CustomerOrder.objects.filter(user=user)
        returning_customer_names = orders_qs.exclude(
            status='cancelled'
        ).values('customer_name').annotate(
            order_count=Count('id')
        ).filter(order_count__gt=1).values_list('customer_name', flat=True)
        returning_customers = customers_qs.filter(full_name__in=returning_customer_names).count()

        # Walk-ins & Enquiries = total check-ins (sent/replied/closed)
        walk_ins_enquiries = CheckIn.objects.filter(user=user).count()

        # Compute monthly customer counts for derived metrics
        today = datetime.today()
        monthly_counts = []
        for i in range(5, -1, -1):
            month_date = today - timedelta(days=30 * i)
            month_start = month_date.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
            if i > 0:
                next_month = month_start.replace(day=28) + timedelta(days=4)
                month_end = next_month - timedelta(days=next_month.day)
            else:
                month_end = today

            count = customers_qs.filter(
                date_registered__gte=month_start,
                date_registered__lte=month_end
            ).count()
            monthly_counts.append(count)

        # Peak Growth: max month-over-month growth %
        peak_growth = 0
        for i in range(1, len(monthly_counts)):
            prev = monthly_counts[i - 1]
            curr = monthly_counts[i]
            if prev > 0:
                growth = ((curr - prev) / prev) * 100
                peak_growth = max(peak_growth, growth)
        peak_growth = round(max(0, peak_growth), 1)

        # Retention Rate: returning / total * 100
        retention_rate = round((returning_customers / total_customers * 100) if total_customers > 0 else 0, 1)

        # Avg Monthly Growth: average of month-over-month growth %
        growth_rates = []
        for i in range(1, len(monthly_counts)):
            prev = monthly_counts[i - 1]
            curr = monthly_counts[i]
            if prev > 0:
                growth_rates.append(((curr - prev) / prev) * 100)
        avg_monthly_growth = round(sum(growth_rates) / len(growth_rates)) if growth_rates else 0

        # New vs Returning ratio
        new_customers = total_customers - returning_customers
        if returning_customers > 0:
            new_vs_returning = f"{round(new_customers / returning_customers)}:1"
        else:
            new_vs_returning = f"{total_customers}:0"

        # Walk-in Conversion: walk-ins / total customers * 100
        walk_in_conversion = round((walk_ins_enquiries / total_customers * 100) if total_customers > 0 else 0, 1)

        # Churn Rate: customers lost / previous month customers
        total_churn = 0
        total_prev_customers = 0
        for i in range(1, len(monthly_counts)):
            prev = monthly_counts[i - 1]
            curr = monthly_counts[i]
            if prev > curr:
                total_churn += prev - curr
            total_prev_customers += prev
        churn_rate = round((total_churn / total_prev_customers * 100) if total_prev_customers > 0 else 0, 1)

        return Response({
            'total_customers': total_customers,
            'total_registered': total_registered,
            'returning_customers': returning_customers,
            'walk_ins_enquiries': walk_ins_enquiries,
            'peak_growth': peak_growth,
            'retention_rate': retention_rate,
            'avg_monthly_growth': avg_monthly_growth,
            'new_vs_returning': new_vs_returning,
            'walk_in_conversion': walk_in_conversion,
            'churn_rate': churn_rate,
        })


class ChartDataView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        from datetime import datetime, timedelta
        from django.db.models import Count
        from customers.models import Customer, CheckIn

        user = request.user
        today = datetime.today()
        labels = []
        total_customers = []
        registered = []
        walk_ins = []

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

            # Total customers registered in this month
            count = Customer.objects.filter(
                user=user,
                date_registered__gte=month_start,
                date_registered__lte=month_end
            ).count()

            # Walk-ins = check-ins in this month
            walk_in_count = CheckIn.objects.filter(
                user=user,
                sent_at__gte=month_start,
                sent_at__lte=month_end
            ).count()

            total_customers.append(count)
            registered.append(count)
            walk_ins.append(walk_in_count)

        return Response({
            'labels': labels,
            'total_customers': total_customers,
            'registered': registered,
            'walk_ins': walk_ins,
        })