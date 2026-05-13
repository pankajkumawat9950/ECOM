from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Review
from .serializers import ReviewSerializer
from orders.views import IsSuperAdmin

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [permissions.IsAuthenticated()]
        return [permissions.AllowAny()]

    @action(detail=True, methods=['patch'], permission_classes=[IsSuperAdmin])
    def moderate(self, request, pk=None):
        review = self.get_object()
        review.is_approved = request.data.get('is_approved', review.is_approved)
        review.save()
        return Response(ReviewSerializer(review).data)
