from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from .models import EmailPreferences, SystemPreferences

User = get_user_model()

class ChangePasswordSerializer(serializers.Serializer):
    """Serializer for changing user password"""
    current_password = serializers.CharField(required=True, write_only=True)
    new_password = serializers.CharField(required=True, write_only=True)
    confirm_password = serializers.CharField(required=True, write_only=True)
    
    def validate_current_password(self, value):
        user = self.context['request'].user
        if not user.check_password(value):
            raise serializers.ValidationError("Current password is incorrect.")
        return value
    
    def validate_new_password(self, value):
        validate_password(value, self.context['request'].user)
        return value
    
    def validate(self, data):
        if data['new_password'] != data['confirm_password']:
            raise serializers.ValidationError("New passwords do not match.")
        return data

class EmailPreferencesSerializer(serializers.ModelSerializer):
    """Serializer for email preferences"""
    
    class Meta:
        model = EmailPreferences
        fields = [
            'receive_notifications',
            'receive_weekly_reports', 
            'receive_monthly_reports',
            'receive_system_alerts',
            'receive_marketing_emails',
            'notification_frequency',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']

class SystemPreferencesSerializer(serializers.ModelSerializer):
    """Serializer for system preferences"""
    
    class Meta:
        model = SystemPreferences
        fields = [
            'default_dashboard_tab',
            'theme',
            'language',
            'timezone',
            'browser_notifications',
            'sound_notifications',
            'auto_refresh_interval',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']

class AccountSettingsSummarySerializer(serializers.Serializer):
    """Serializer for account settings summary"""
    email_preferences = EmailPreferencesSerializer()
    system_preferences = SystemPreferencesSerializer() 