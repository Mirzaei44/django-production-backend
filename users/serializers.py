from rest_framework import serializers
from .services.auth_service import AuthService


class RegisterSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=8)

    def create(self, validated_data):
        return AuthService.create_user(**validated_data)