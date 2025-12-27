from rest_framework import serializers
from .models import MediaItem, Comment

# 1. Comment Serializer
class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'

# 2. Media Item Serializer (Updated)
class MediaItemSerializer(serializers.ModelSerializer):
    # 👇 Nested Serializer: Har post ke sath uske comments ki list aayegi
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = MediaItem
        fields = '__all__'