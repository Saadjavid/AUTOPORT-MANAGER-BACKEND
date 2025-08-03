from django.urls import path
from . import views

urlpatterns = [
    path('profile/', views.user_profile_view, name='user-profile'),
    path('profile/update/', views.user_profile_update_view, name='user-profile-update'),
] 