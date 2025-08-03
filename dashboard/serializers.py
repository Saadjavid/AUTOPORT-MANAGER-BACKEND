from rest_framework import serializers
from django.db.models import Sum, Count, Avg
from cars.models import Car
from exports.models import Export
from datetime import datetime, timedelta


class DashboardStatsSerializer(serializers.Serializer):
    """Serializer for dashboard statistics"""
    total_cars = serializers.IntegerField()
    ready_for_export = serializers.IntegerField()
    in_transit = serializers.IntegerField()
    imported = serializers.IntegerField()
    total_value = serializers.DecimalField(max_digits=12, decimal_places=2)
    average_price = serializers.DecimalField(max_digits=10, decimal_places=2)
    unique_models = serializers.IntegerField()
    countries = serializers.IntegerField()
    monthly_sales = serializers.ListField(child=serializers.IntegerField())
    inventory_status = serializers.ListField(child=serializers.DictField())


class AnalyticsSerializer(serializers.Serializer):
    """Serializer for analytics data"""
    sales_trend = serializers.ListField(child=serializers.DictField())
    top_models = serializers.ListField(child=serializers.DictField())
    top_countries = serializers.ListField(child=serializers.DictField())


class SearchResultSerializer(serializers.Serializer):
    """Serializer for search results"""
    type = serializers.CharField()
    id = serializers.IntegerField()
    title = serializers.CharField()
    description = serializers.CharField()
    url = serializers.CharField() 