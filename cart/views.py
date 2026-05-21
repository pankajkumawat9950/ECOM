from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import CartItem
from .serializers import CartItemSerializer
from products.models import Product
from orders.models import Order

class CartViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = CartItemSerializer

    def get_queryset(self):
        return CartItem.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        product_id = serializer.validated_data.get('product_id')
        try:
            product = Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            from rest_framework.exceptions import ValidationError
            raise ValidationError({'product_id': 'Product does not exist'})
        serializer.save(user=self.request.user, product=product)

    def list(self, request):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        subtotal = sum(item.product.price * item.quantity for item in queryset)
        shipping = 0 if subtotal >= 5000 or subtotal == 0 else 250
        
        return Response({
            'items': serializer.data,
            'summary': {
                'subtotal': subtotal,
                'shipping': shipping,
                'shipping_label': "Complimentary" if shipping == 0 and subtotal > 0 else f"₹{shipping}",
                'total': subtotal + shipping
            }
        })

    @action(detail=False, methods=['post'])
    def checkout(self, request):
        cart_items = self.get_queryset()
        if not cart_items.exists():
            return Response({'message': 'Cart is empty'}, status=status.HTTP_400_BAD_REQUEST)

        subtotal = sum(item.product.price * item.quantity for item in cart_items)
        shipping = 0 if subtotal >= 5000 else 250
        total = subtotal + shipping

        order = Order.objects.create(
            user=request.user,
            items=[{
                'product_id': str(item.product.id),
                'name': item.product.name,
                'price': float(item.product.price),
                'quantity': item.quantity,
                'size': item.size
            } for item in cart_items],
            total=total,
            shipping=shipping
        )
        cart_items.delete()
        return Response({'message': 'Order placed', 'order_id': order.id}, status=status.HTTP_201_CREATED)
