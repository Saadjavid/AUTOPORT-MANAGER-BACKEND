from django.urls import path
from . import views

urlpatterns = [
    path('', views.export_list_view, name='export-list'),
    path('create/', views.export_create_view, name='export-create'),
    path('<int:export_id>/', views.export_detail_view, name='export-detail'),
    path('<int:export_id>/update/', views.export_update_view, name='export-update'),
    path('<int:export_id>/status/', views.export_status_update_view, name='export-status-update'),
    path('<int:export_id>/delete/', views.export_delete_view, name='export-delete'),
] 