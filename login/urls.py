from django.urls import path
from .views import (
    register, login_view, logout_view, profile_view, update_profile,
    change_name, change_password, change_email, change_headline,
    RegisterAPI, LoginAPI, LogoutAPI, ProfileAPI, UpdateProfileAPI,
    ChangeNameAPI, ChangePasswordAPI, ChangeEmailAPI, ChangeHeadlineAPI
)
from django.contrib.auth.decorators import login_required



app_name = 'login'
urlpatterns = [
    path('', login_view, name='login'),
    path('login/', login_view, name='login_legacy'),
    path('register/', register, name='register'),
    path('logout/', logout_view, name='logout'),
    path('profile/', login_required(profile_view), name='profile'),
    path('update_profile/', login_required(update_profile), name='update_profile'),
    path('change-name/', login_required(change_name), name='change_name'),
    path('change-password/', login_required(change_password), name='change_password'),
    path('change-email/', login_required(change_email), name='change_email'),
    path('change-headline/', login_required(change_headline), name='change_headline'),


    path('api/register/', RegisterAPI.as_view(), name='api_register'),
    path('api/login/', LoginAPI.as_view(), name='api_login'),
    path('api/logout/', LogoutAPI.as_view(), name='api_logout'),
    path('api/profile/', ProfileAPI.as_view(), name='api_profile'),
    path('api/update_profile/', UpdateProfileAPI.as_view(), name='api_update_profile'),
    path('api/change_name/', ChangeNameAPI.as_view(), name='api_change_name'),
    path('api/change_password/', ChangePasswordAPI.as_view(), name='api_change_password'),
    path('api/change_email/', ChangeEmailAPI.as_view(), name='api_change_email'),
    path('api/change_headline/', ChangeHeadlineAPI.as_view(), name='api_change_headline'),]
