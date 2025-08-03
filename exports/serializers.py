from rest_framework import serializers
from .models import Export, ExportItem
from cars.serializers import CarSerializer


class ExportItemSerializer(serializers.ModelSerializer):
    """Serializer for ExportItem model"""
    car = CarSerializer(read_only=True)
    car_id = serializers.IntegerField(write_only=True)
    total_value = serializers.ReadOnlyField()
    
    class Meta:
        model = ExportItem
        fields = ['id', 'car', 'car_id', 'quantity', 'total_value', 'created_at']
        read_only_fields = ['id', 'total_value', 'created_at']


class ExportSerializer(serializers.ModelSerializer):
    """Serializer for Export model"""
    user = serializers.ReadOnlyField(source='user.email')
    export_items = ExportItemSerializer(many=True, read_only=True)
    total_items = serializers.ReadOnlyField()
    total_value = serializers.ReadOnlyField()
    
    class Meta:
        model = Export
        fields = [
            'id', 'destination_country', 'shipping_method', 'status',
            'expected_delivery_date', 'tracking_number', 'notes',
            'user', 'created_at', 'updated_at', 'export_items',
            'total_items', 'total_value'
        ]
        read_only_fields = ['id', 'user', 'created_at', 'updated_at', 'total_items', 'total_value']


class ExportCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating new exports"""
    car_ids = serializers.ListField(
        child=serializers.IntegerField(),
        write_only=True,
        help_text="List of car IDs to include in this export"
    )
    
    class Meta:
        model = Export
        fields = [
            'destination_country', 'shipping_method', 'expected_delivery_date',
            'notes', 'car_ids'
        ]
    
    def create(self, validated_data):
        car_ids = validated_data.pop('car_ids', [])
        validated_data['user'] = self.context['request'].user
        export = super().create(validated_data)
        
        # Create export items for each car
        for car_id in car_ids:
            ExportItem.objects.create(
                export=export,
                car_id=car_id,
                quantity=1  # Default quantity, can be modified later
            )
        
        return export


class ExportUpdateSerializer(serializers.ModelSerializer):
    """Serializer for updating exports"""
    
    class Meta:
        model = Export
        fields = [
            'destination_country', 'shipping_method', 'status',
            'expected_delivery_date', 'tracking_number', 'notes'
        ]
    
    def update(self, instance, validated_data):
        # Ensure user can only update their own exports
        if instance.user != self.context['request'].user:
            raise serializers.ValidationError("You can only update your own exports.")
        return super().update(instance, validated_data)


class ExportStatusUpdateSerializer(serializers.ModelSerializer):
    """Serializer for updating export status"""
    
    class Meta:
        model = Export
        fields = ['status', 'tracking_number', 'notes']
    
    def update(self, instance, validated_data):
        # Ensure user can only update their own exports
        if instance.user != self.context['request'].user:
            raise serializers.ValidationError("You can only update your own exports.")
        return super().update(instance, validated_data) 