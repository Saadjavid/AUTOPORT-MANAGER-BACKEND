from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class EmailPreferences(models.Model):
    """Model for storing user email preferences"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='email_preferences')
    
    # Email notification settings
    receive_notifications = models.BooleanField(default=True)
    receive_weekly_reports = models.BooleanField(default=True)
    receive_monthly_reports = models.BooleanField(default=True)
    receive_system_alerts = models.BooleanField(default=True)
    receive_marketing_emails = models.BooleanField(default=False)
    
    # Email frequency settings
    notification_frequency = models.CharField(
        max_length=20,
        choices=[
            ('immediate', 'Immediate'),
            ('daily', 'Daily Digest'),
            ('weekly', 'Weekly Digest'),
        ],
        default='immediate'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Email Preference'
        verbose_name_plural = 'Email Preferences'
    
    def __str__(self):
        return f"Email Preferences for {self.user.email}"

class SystemPreferences(models.Model):
    """Model for storing user system preferences"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='system_preferences')
    
    # Dashboard settings
    default_dashboard_tab = models.CharField(
        max_length=20,
        choices=[
            ('overview', 'Overview'),
            ('inventory', 'Inventory'),
            ('exports', 'Exports'),
            ('analytics', 'Analytics'),
        ],
        default='overview'
    )
    
    # Display settings
    theme = models.CharField(
        max_length=20,
        choices=[
            ('light', 'Light'),
            ('dark', 'Dark'),
            ('auto', 'Auto'),
        ],
        default='light'
    )
    
    language = models.CharField(
        max_length=10,
        choices=[
            ('en', 'English'),
            ('es', 'Spanish'),
            ('fr', 'French'),
            ('de', 'German'),
        ],
        default='en'
    )
    
    timezone = models.CharField(max_length=50, default='UTC')
    
    # Notification settings
    browser_notifications = models.BooleanField(default=True)
    sound_notifications = models.BooleanField(default=False)
    
    # Data settings
    auto_refresh_interval = models.IntegerField(
        choices=[
            (30, '30 seconds'),
            (60, '1 minute'),
            (300, '5 minutes'),
            (600, '10 minutes'),
        ],
        default=60
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'System Preference'
        verbose_name_plural = 'System Preferences'
    
    def __str__(self):
        return f"System Preferences for {self.user.email}"
