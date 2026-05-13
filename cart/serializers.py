from rest_framework import serializers
from .models import CartItem
from products.serializers import ProductSerializer

class CartItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.UUIDField(write_only=True)
    class Meta:
        model = CartItem
        fields = ('id', 'product', 'product_id', 'size', 'quantity')
