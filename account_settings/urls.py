from django.urls import path
from . import views

urlpatterns = [
    path('password/change/', views.change_password_view, name='change-password'),
    path('email-preferences/', views.email_preferences_view, name='email-preferences'),
    path('system-preferences/', views.system_preferences_view, name='system-preferences'),
    path('summary/', views.account_settings_summary_view, name='account-settings-summary'),
] 