from rest_framework import serializers
from .models import CustomUser


class UserProfileSerializer(serializers.ModelSerializer):
    """Serializer for user profile data"""
    full_name = serializers.ReadOnlyField()
    
    class Meta:
        model = CustomUser
        fields = [
            'id', 'email', 'first_name', 'last_name', 'full_name',
            'role', 'company', 'phone', 'avatar_url', 'created_at'
        ]
        read_only_fields = ['id', 'email', 'role', 'created_at']


class UserProfileUpdateSerializer(serializers.ModelSerializer):
    """Serializer for updating user profile"""
    
    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'company', 'phone', 'avatar_url']
    
    def update(self, instance, validated_data):
        # Ensure user can only update their own profile
        if instance != self.context['request'].user:
            raise serializers.ValidationError("You can only update your own profile.")
        return super().update(instance, validated_data) 