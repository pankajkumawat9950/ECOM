from rest_framework import serializers
from .models import Category, Product, ProductImage

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ('id', 'image', 'alt_text')

class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    oldPrice = serializers.DecimalField(source='old_price', max_digits=10, decimal_places=2, required=False, allow_null=True)
    reviewsCount = serializers.IntegerField(source='reviews_count', read_only=True)
    mainImage = serializers.ImageField(source='main_image')
    gallery = ProductImageSerializer(source='gallery_images', many=True, read_only=True)
    
    class Meta:
        model = Product
        fields = (
            'id', 'name', 'price', 'oldPrice', 'description', 'category', 
            'category_name', 'rating', 'reviewsCount', 'sizes', 'colors', 'materials', 
            'mainImage', 'gallery', 'metadata', 'created_at', 'updated_at'
        )
