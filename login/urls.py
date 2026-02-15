from django.urls import path
from . import views
from .views import register, login_view, profile_view, update_profile, change_name, change_password, change_email


urlpatterns = [
    path('register/', register, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', profile_view, name='profile'),
    path('update_profile/', update_profile, name='update_profile'),
    path('change-name/', change_name, name='change_name'),
    path('change-password/', change_password, name='change_password'),
    path('change_email/', change_email, name='change_email'),
]
