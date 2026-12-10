from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from dashboard.serializers import DashboardStatsSerializer, ChartDataSerializer
from datetime import datetime, timedelta
from django.db.models import Count
from django.db.models import Q
from customers.models import Customer, CustomerOrder, CheckIn, ServiceVisit


class DashboardStatsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        
        # Get filter parameters
        timeframe = request.query_params.get('timeframe', 'monthly')  # weekly, monthly, yearly
        segment = request.query_params.get('segment', 'all')  # all, new, returning, walkins
        
        # Calculate date range based on timeframe
        today = datetime.today()
        if timeframe == 'weekly':
            days_back = 7 * 12  # 12 weeks
            period_start = today - timedelta(days=days_back)
        elif timeframe == 'yearly':
            days_back = 365 * 2  # 2 years
            period_start = today - timedelta(days=days_back)
        else:  # monthly (default)
            days_back = 30 * 6  # 6 months
            period_start = today - timedelta(days=days_back)

        # Base queryset
        customers_qs = Customer.objects.filter(user=user)
        orders_qs = CustomerOrder.objects.filter(user=user)
        checkins_qs = CheckIn.objects.filter(user=user)

        # Apply segment filter to base counts
        if segment == 'new':
            # New customers = total - returning
            order_returning_names = orders_qs.exclude(status='cancelled').values('customer_name').annotate(
                order_count=Count('id')
            ).filter(order_count__gt=1).values_list('customer_name', flat=True)
            service_returning_names = ServiceVisit.objects.filter(
                user=user, status='completed'
            ).values('customer_name').annotate(
                visit_count=Count('id')
            ).filter(visit_count__gt=1).values_list('customer_name', flat=True)
            returning_names = set(list(order_returning_names) + list(service_returning_names))
            customers_qs = customers_qs.exclude(full_name__in=returning_names)
        elif segment == 'returning':
            order_returning_names = orders_qs.exclude(status='cancelled').values('customer_name').annotate(
                order_count=Count('id')
            ).filter(order_count__gt=1).values_list('customer_name', flat=True)
            service_returning_names = ServiceVisit.objects.filter(
                user=user, status='completed'
            ).values('customer_name').annotate(
                visit_count=Count('id')
            ).filter(visit_count__gt=1).values_list('customer_name', flat=True)
            returning_names = set(list(order_returning_names) + list(service_returning_names))
            customers_qs = customers_qs.filter(full_name__in=returning_names)
        elif segment == 'walkins':
            # For walk-ins segment, we use check-ins count
            walk_ins_enquiries = checkins_qs.count()
            total_customers = walk_ins_enquiries
            total_registered = 0
            returning_customers = 0
        else:  # all
            pass

        total_customers = customers_qs.count()
        total_registered = total_customers

        # Returning customers (orders OR completed service visits)
        order_returning_names = orders_qs.exclude(
            status='cancelled'
        ).values('customer_name').annotate(
            order_count=Count('id')
        ).filter(order_count__gt=1).values_list('customer_name', flat=True)

        service_returning_names = ServiceVisit.objects.filter(
            user=user,
            status='completed'
        ).values('customer_name').annotate(
            visit_count=Count('id')
        ).filter(visit_count__gt=1).values_list('customer_name', flat=True)

        returning_customer_names = set(list(order_returning_names) + list(service_returning_names))
        returning_customers = Customer.objects.filter(user=user, full_name__in=returning_customer_names).count()

        # Walk-ins & Enquiries
        walk_ins_enquiries = checkins_qs.count()

        # Compute period-based monthly/weekly counts for derived metrics
        monthly_counts = []
        num_periods = 6 if timeframe == 'monthly' else (12 if timeframe == 'weekly' else 12)
        period_delta = timedelta(days=30) if timeframe != 'weekly' else timedelta(days=7)
        
        for i in range(num_periods - 1, -1, -1):
            period_date = today - period_delta * i
            if timeframe == 'weekly':
                period_start = period_date - timedelta(days=period_date.weekday())
                period_end = period_start + timedelta(days=6, hours=23, minutes=59, seconds=59)
            elif timeframe == 'yearly':
                period_start = period_date.replace(month=1, day=1, hour=0, minute=0, second=0, microsecond=0)
                if i > 0:
                    period_end = period_start.replace(year=period_start.year + 1) - timedelta(seconds=1)
                else:
                    period_end = today
            else:  # monthly
                period_start = period_date.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
                if i > 0:
                    next_month = period_start.replace(day=28) + timedelta(days=4)
                    period_end = next_month - timedelta(days=next_month.day)
                else:
                    period_end = today

            count = Customer.objects.filter(
                user=user,
                date_registered__gte=period_start,
                date_registered__lte=period_end
            ).count()
            monthly_counts.append(count)

        # Peak Growth: max period-over-period growth %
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

        # Avg Period Growth: average of period-over-period growth %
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

        # Churn Rate: customers lost / previous period customers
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
        user = request.user
        
        # Get filter parameters
        timeframe = request.query_params.get('timeframe', 'monthly')
        segment = request.query_params.get('segment', 'all')
        
        today = datetime.today()
        labels = []
        total_customers = []
        new_customers = []
        returning_customers = []
        walk_ins = []

        # Determine number of periods and delta
        if timeframe == 'weekly':
            num_periods = 12
            period_delta = timedelta(days=7)
        elif timeframe == 'yearly':
            num_periods = 12
            period_delta = timedelta(days=365)
        else:  # monthly
            num_periods = 6
            period_delta = timedelta(days=30)

        for i in range(num_periods - 1, -1, -1):
            period_date = today - period_delta * i
            
            if timeframe == 'weekly':
                period_start = period_date - timedelta(days=period_date.weekday())
                period_end = period_start + timedelta(days=6, hours=23, minutes=59, seconds=59)
                label = f"W{period_start.strftime('%V')}"
            elif timeframe == 'yearly':
                period_start = period_date.replace(month=1, day=1, hour=0, minute=0, second=0, microsecond=0)
                if i > 0:
                    period_end = period_start.replace(year=period_start.year + 1) - timedelta(seconds=1)
                else:
                    period_end = today
                label = period_date.strftime('%Y')
            else:  # monthly
                period_start = period_date.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
                if i > 0:
                    next_month = period_start.replace(day=28) + timedelta(days=4)
                    period_end = next_month - timedelta(days=next_month.day)
                else:
                    period_end = today
                label = period_date.strftime('%b')

            labels.append(label)

            # Base queries for this period
            period_customers = Customer.objects.filter(
                user=user,
                date_registered__gte=period_start,
                date_registered__lte=period_end
            )
            
            # Returning customers in this period - orders OR completed service visits
            order_returning_names = CustomerOrder.objects.filter(
                user=user,
                status__in=['completed', 'delivered'],
                ordered_at__gte=period_start,
                ordered_at__lte=period_end
            ).values('customer_name').annotate(
                order_count=Count('id')
            ).filter(order_count__gt=1).values_list('customer_name', flat=True)

            service_returning_names = ServiceVisit.objects.filter(
                user=user,
                status='completed',
                visit_date__gte=period_start,
                visit_date__lte=period_end
            ).values('customer_name').annotate(
                visit_count=Count('id')
            ).filter(visit_count__gt=1).values_list('customer_name', flat=True)

            returning_names = set(list(order_returning_names) + list(service_returning_names))
            
            period_returning = period_customers.filter(full_name__in=returning_names).count()
            period_new = period_customers.count() - period_returning
            
            # Walk-ins in this period
            period_walkins = CheckIn.objects.filter(
                user=user,
                sent_at__gte=period_start,
                sent_at__lte=period_end
            ).count()

            # Apply segment filter
            if segment == 'new':
                total_customers.append(period_new)
                new_customers.append(period_new)
                returning_customers.append(0)
                walk_ins.append(0)
            elif segment == 'returning':
                total_customers.append(period_returning)
                new_customers.append(0)
                returning_customers.append(period_returning)
                walk_ins.append(0)
            elif segment == 'walkins':
                total_customers.append(period_walkins)
                new_customers.append(0)
                returning_customers.append(0)
                walk_ins.append(period_walkins)
            else:  # all
                total_customers.append(period_customers.count())
                new_customers.append(period_new)
                returning_customers.append(period_returning)
                walk_ins.append(period_walkins)

        return Response({
            'labels': labels,
            'total_customers': total_customers,
            'new_customers': new_customers,
            'returning_customers': returning_customers,
            'walk_ins': walk_ins,
        })