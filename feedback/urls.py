from django.urls import path
from .views import feedback_list, create_feedback, update_feedback, delete_feedback, feedback_list_api


urlpatterns = [
    
    path('feedbacks/', feedback_list, name='feedback_list'),
    path('feedbacks/create/', create_feedback, name='create_feedback'),
    path('feedbacks/<int:feedback_id>/update/', update_feedback, name='update_feedback'),
    path('feedbacks/<int:feedback_id>/delete/', delete_feedback, name='delete_feedback'),

]