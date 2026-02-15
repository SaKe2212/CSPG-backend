from rest_framework import serializers
from .models import Feedback


class FeedbackSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Feedback
        fields = ['id', 'content', 'rating', 'created_at', 'user']
        read_only_fields = ['id', 'created_at', 'user']