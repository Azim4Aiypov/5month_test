from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Post, Comment

User = get_user_model()

class UserSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username')


class CommentSerializer(serializers.ModelSerializer):
    author = UserSimpleSerializer(read_only=True)
    author_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source='author', write_only=True, required=False
    )

    class Meta:
        model = Comment
        fields = ('id', 'post', 'author', 'author_id', 'body', 'created_at', 'updated_at', 'is_approved')
        read_only_fields = ('id', 'created_at', 'updated_at', 'is_approved', 'author')

    def create(self, validated_data):
        # author is set in view from request.user; fallback if provided
        author = self.context.get('request').user
        validated_data['author'] = author
        return super().create(validated_data)


class PostListSerializer(serializers.ModelSerializer):
    author = UserSimpleSerializer(read_only=True)
    comments_count = serializers.IntegerField(source='comments.count', read_only=True)

    class Meta:
        model = Post
        fields = ('id', 'title', 'author', 'created_at', 'updated_at', 'is_published', 'comments_count')


class PostDetailSerializer(serializers.ModelSerializer):
    author = UserSimpleSerializer(read_only=True)
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = ('id', 'title', 'body', 'author', 'created_at', 'updated_at', 'is_published', 'comments')
        read_only_fields = ('id', 'created_at', 'updated_at', 'author')

class PostCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['title', 'body', 'is_published']
