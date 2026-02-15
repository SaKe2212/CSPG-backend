from rest_framework import serializers
from .models import Profile
from django.contrib.auth import get_user_model, authenticate
from ..main import UserSerializer


class ProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer()

    class Meta:
        model = Profile
        fields = ('bio','user', 'first_name', 'last_name', 'birth_date','headline', 'description')


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        user = authenticate(username=attrs['username'], password=attrs['password'])
        if not user:
            raise serializers.ValidationError("Invalid username or password.")
        return user
