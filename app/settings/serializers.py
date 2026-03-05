import re
from rest_framework import serializers
from app.settings.models import Settings


class SettingsSerializer(serializers.ModelSerializer):

    class Meta:
        model = Settings
        fields = [
            "id",
            "title",
            "description",
            "key",
            "is_public",
            "updated_at"
        ]
        read_only_fields = ["updated_at"]

    def validate_key(self, value):

        if not re.match(r'^[a-z_]+$', value):
            raise serializers.ValidationError(
                "Key должен содержать только латиницу и нижнее подчеркивание"
            )

        return value

    def validate_title(self, value):

        if len(value) < 3:
            raise serializers.ValidationError(
                "Title должен быть минимум 3 символа"
            )

        return value

    def validate_description(self, value):

        if len(value) < 10:
            raise serializers.ValidationError(
                "Description должен быть минимум 10 символов"
            )

        return value