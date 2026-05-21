from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import WishlistItem
from .serializers import WishlistItemSerializer
from products.models import Product

class WishlistViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = WishlistItemSerializer

    def get_queryset(self):
        return WishlistItem.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        product_id = serializer.validated_data.get('product_id')
        try:
            product = Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            from rest_framework.exceptions import ValidationError
            raise ValidationError({'product_id': 'Product does not exist'})
        serializer.save(user=self.request.user, product=product)

    @action(detail=False, methods=['post'], url_path='toggle/(?P<product_id>[^/.]+)')
    def toggle(self, request, product_id=None):
        wishlist_item = WishlistItem.objects.filter(user=request.user, product_id=product_id).first()
        if wishlist_item:
            wishlist_item.delete()
            return Response({'message': 'Removed from wishlist'}, status=status.HTTP_200_OK)
        else:
            try:
                product = Product.objects.get(id=product_id)
            except Product.DoesNotExist:
                return Response({'message': 'Product not found'}, status=status.HTTP_404_NOT_FOUND)
            WishlistItem.objects.create(user=request.user, product=product)
            return Response({'message': 'Added to wishlist'}, status=status.HTTP_201_CREATED)
