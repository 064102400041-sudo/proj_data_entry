from .models import Content
from rest_framework import serializers

class ContentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Content
        fields = ['__all__']