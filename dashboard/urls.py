from django.urls import path
from dashboard.views import DashboardStatsView, ChartDataView

urlpatterns = [
    path('stats/', DashboardStatsView.as_view(), name='dashboard-stats'),
    path('chart/', ChartDataView.as_view(), name='chart-data'),
]