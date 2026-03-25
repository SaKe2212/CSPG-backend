from django.urls import path
from .views import (
    feedback_list, create_feedback, update_feedback, delete_feedback,
    feedback_list_api, create_feedback_api, update_feedback_api, delete_feedback_api,
    like_feedback_api, dislike_feedback_api
)

urlpatterns = [
    path('feedbacks/', feedback_list, name='feedback_list'),
    path('feedbacks/create/', create_feedback, name='create_feedback'),
    path('feedbacks/update/<int:feedback_id>/', update_feedback, name='update_feedback'),
    path('feedbacks/delete/<int:feedback_id>/', delete_feedback, name='delete_feedback'),

    path('api/feedbacks/', feedback_list_api, name='api_feedback_list'),
    path('api/feedbacks/create/', create_feedback_api, name='api_create_feedback'),
    path('api/feedbacks/update/<int:feedback_id>/', update_feedback_api, name='api_update_feedback'),
    path('api/feedbacks/delete/<int:feedback_id>/', delete_feedback_api, name='api_delete_feedback'),
    path('api/feedbacks/<int:feedback_id>/like/', like_feedback_api, name='api_like_feedback'),
    path('api/feedbacks/<int:feedback_id>/dislike/', dislike_feedback_api, name='api_dislike_feedback'),
]