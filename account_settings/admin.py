from django.contrib import admin
from .models import EmailPreferences, SystemPreferences

@admin.register(EmailPreferences)
class EmailPreferencesAdmin(admin.ModelAdmin):
    list_display = ['user', 'receive_notifications', 'notification_frequency', 'updated_at']
    list_filter = ['receive_notifications', 'notification_frequency', 'created_at']
    search_fields = ['user__email', 'user__first_name', 'user__last_name']
    readonly_fields = ['created_at', 'updated_at']

@admin.register(SystemPreferences)
class SystemPreferencesAdmin(admin.ModelAdmin):
    list_display = ['user', 'theme', 'language', 'default_dashboard_tab', 'updated_at']
    list_filter = ['theme', 'language', 'default_dashboard_tab', 'browser_notifications', 'created_at']
    search_fields = ['user__email', 'user__first_name', 'user__last_name']
    readonly_fields = ['created_at', 'updated_at']
