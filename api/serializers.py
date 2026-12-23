from django.contrib.auth.models import User
from rest_framework import serializers


class RegisterSerializer(serializers.ModelSerializer):
    # ModelSerializer adds the unique check on username, which yields a 400.
    password = serializers.CharField(write_only=True, trim_whitespace=False)
    email = serializers.EmailField(max_length=254)
    company_name = serializers.CharField(max_length=255)

    class Meta:
        model = User
        fields = ["username", "password", "company_name", "email"]


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(trim_whitespace=False)
