from django_filters import rest_framework as filters
from django.db import models
from .models import Product

class ProductFilter(filters.FilterSet):
    category = filters.CharFilter(field_name="category__name")
    q = filters.CharFilter(method='filter_search')
    minPrice = filters.NumberFilter(field_name="price", lookup_expr='gte')
    maxPrice = filters.NumberFilter(field_name="price", lookup_expr='lte')
    
    class Meta:
        model = Product
        fields = ['category', 'minPrice', 'maxPrice']

    def filter_search(self, queryset, name, value):
        return queryset.filter(
            models.Q(name__icontains=value) | 
            models.Q(description__icontains=value)
        )
