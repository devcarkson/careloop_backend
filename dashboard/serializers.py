from rest_framework import serializers


class DashboardStatsSerializer(serializers.Serializer):
    total_customers = serializers.IntegerField()
    total_registered = serializers.IntegerField()
    returning_customers = serializers.IntegerField()
    walk_ins_enquiries = serializers.IntegerField()
    peak_growth = serializers.FloatField()
    retention_rate = serializers.FloatField()
    avg_monthly_growth = serializers.FloatField()
    new_vs_returning = serializers.CharField()
    walk_in_conversion = serializers.FloatField()
    churn_rate = serializers.FloatField()


class ChartDataSerializer(serializers.Serializer):
    labels = serializers.ListField(child=serializers.CharField())
    total_customers = serializers.ListField(child=serializers.FloatField())
    registered = serializers.ListField(child=serializers.FloatField())
    walk_ins = serializers.ListField(child=serializers.FloatField())