from apps.models import Table
from rest_framework import serializers


class RetrieveTableSerializer(serializers.ModelSerializer):
    class Meta:
        model = Table
        fields = ['id', 'name', 'description', 'datetime_at', 'url', 'image', 'views']
        read_only_fields = ['views']
