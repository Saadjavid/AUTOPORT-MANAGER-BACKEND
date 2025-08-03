from rest_framework import serializers
from .models import Car, Activity


class ActivitySerializer(serializers.ModelSerializer):
    """Serializer for Activity model"""
    user = serializers.ReadOnlyField(source='user.email')
    action_display = serializers.ReadOnlyField(source='get_action_display')
    time_ago = serializers.SerializerMethodField()
    
    class Meta:
        model = Activity
        fields = [
            'id', 'user', 'action', 'action_display', 'description', 
            'details', 'created_at', 'time_ago'
        ]
        read_only_fields = ['id', 'user', 'created_at']
    
    def get_time_ago(self, obj):
        """Return human-readable time ago"""
        from django.utils import timezone
        from datetime import timedelta
        
        now = timezone.now()
        diff = now - obj.created_at
        
        if diff.days > 0:
            return f"{diff.days} day{'s' if diff.days != 1 else ''} ago"
        elif diff.seconds >= 3600:
            hours = diff.seconds // 3600
            return f"{hours} hour{'s' if hours != 1 else ''} ago"
        elif diff.seconds >= 60:
            minutes = diff.seconds // 60
            return f"{minutes} minute{'s' if minutes != 1 else ''} ago"
        else:
            return "Just now"


class CarSerializer(serializers.ModelSerializer):
    """Serializer for Car model"""
    user = serializers.ReadOnlyField(source='user.email')
    formatted_price = serializers.ReadOnlyField()
    formatted_total_value = serializers.ReadOnlyField()
    
    class Meta:
        model = Car
        fields = [
            'id', 'model', 'year', 'quantity', 'price', 'status', 'country',
            'image', 'total_value', 'user', 'created_at', 'updated_at',
            'formatted_price', 'formatted_total_value'
        ]
        read_only_fields = ['id', 'total_value', 'user', 'created_at', 'updated_at']


class CarCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating new cars"""
    
    class Meta:
        model = Car
        fields = ['model', 'year', 'quantity', 'price', 'status', 'country', 'image']
    
    def create(self, validated_data):
        # Set the user from the request
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class CarUpdateSerializer(serializers.ModelSerializer):
    """Serializer for updating cars"""
    
    class Meta:
        model = Car
        fields = ['model', 'year', 'quantity', 'price', 'status', 'country', 'image']
    
    def update(self, instance, validated_data):
        # Ensure user can only update their own cars
        if instance.user != self.context['request'].user:
            raise serializers.ValidationError("You can only update your own cars.")
        return super().update(instance, validated_data)


class CarListSerializer(serializers.ModelSerializer):
    """Serializer for listing cars with pagination"""
    user = serializers.ReadOnlyField(source='user.email')
    formatted_price = serializers.ReadOnlyField()
    formatted_total_value = serializers.ReadOnlyField()
    
    class Meta:
        model = Car
        fields = [
            'id', 'model', 'year', 'quantity', 'price', 'status', 'country',
            'image', 'total_value', 'user', 'created_at',
            'formatted_price', 'formatted_total_value'
        ]
        read_only_fields = ['id', 'total_value', 'user', 'created_at'] 