from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from dashboard.serializers import DashboardStatsSerializer, ChartDataSerializer


class DashboardStatsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        from customers.models import Customer
        total_customers = Customer.objects.filter(user=user).count()

        return Response({
            'total_customers': total_customers,
            'total_registered': 123,
            'returning_customers': 1200,
            'walk_ins_enquiries': 4321,
        })


class ChartDataView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            'labels': ['Jul', 'Aug', 'Sep', 'Oct', 'Nov'],
            'total_customers': [100, 123.4, 110, 115, 120],
            'registered': [80, 90, 85, 95, 100],
            'walk_ins': [20, 33.4, 25, 20, 20],
        })