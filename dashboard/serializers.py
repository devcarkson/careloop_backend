from rest_framework import serializers


class DashboardStatsSerializer(serializers.Serializer):
    total_customers = serializers.IntegerField()
    total_registered = serializers.IntegerField()
    returning_customers = serializers.IntegerField()
    walk_ins_enquiries = serializers.IntegerField()


class ChartDataSerializer(serializers.Serializer):
    labels = serializers.ListField(child=serializers.CharField())
    total_customers = serializers.ListField(child=serializers.FloatField())
    registered = serializers.ListField(child=serializers.FloatField())
    walk_ins = serializers.ListField(child=serializers.FloatField())