from django.urls import path
from . import views

urlpatterns = [
    path('', views.car_list_view, name='car-list'),
    path('create/', views.car_create_view, name='car-create'),
    path('<int:car_id>/', views.car_detail_view, name='car-detail'),
    path('<int:car_id>/update/', views.car_update_view, name='car-update'),
    path('<int:car_id>/delete/', views.car_delete_view, name='car-delete'),
    path('activities/', views.activity_list_view, name='activity-list'),
] 