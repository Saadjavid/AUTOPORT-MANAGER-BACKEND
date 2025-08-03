from django.urls import path
from . import views

urlpatterns = [
    path('stats/', views.dashboard_stats_view, name='dashboard-stats'),
    path('analytics/', views.analytics_view, name='analytics'),
    path('search/', views.search_view, name='search'),
] 