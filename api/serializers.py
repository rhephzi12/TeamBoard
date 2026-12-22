from django.contrib.auth.models import User
from rest_framework import serializers

from .models import KBEntry


class RegisterSerializer(serializers.Serializer):

    username = serializers.CharField(max_length=150)

    password = serializers.CharField(
        write_only=True,
        style={"input_type": "password"}
    )

    company_name = serializers.CharField(max_length=255)

    email = serializers.EmailField()

    def validate_username(self, value):

        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError(
                "Username already exists."
            )

        return value

    def validate_password(self, value):
        from django.contrib.auth.password_validation import (
            validate_password
        )

        validate_password(value)
        return value


class LoginSerializer(serializers.Serializer):

    username = serializers.CharField()

    password = serializers.CharField(
        write_only=True
    )


class KBEntrySerializer(serializers.ModelSerializer):

    class Meta:

        model = KBEntry

        fields = [
            "id",
            "question",
            "answer",
            "category"
        ]


class QuerySerializer(serializers.Serializer):

    search = serializers.CharField(
        max_length=255,
        allow_blank=False,
        trim_whitespace=True
    )