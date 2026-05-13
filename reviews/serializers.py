from rest_framework import serializers
from .models import Review

class ReviewSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.first_name', read_only=True)
    user_initials = serializers.CharField(source='user.initials', read_only=True)
    class Meta:
        model = Review
        fields = ('id', 'user_name', 'user_initials', 'rating', 'comment', 'is_approved', 'created_at')
