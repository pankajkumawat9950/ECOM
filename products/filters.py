from django_filters import rest_framework as filters
from django.db import models
from .models import Product
import json

class ProductFilter(filters.FilterSet):
    category = filters.UUIDFilter(field_name="category__id")
    categoryName = filters.CharFilter(field_name="category__name")
    q = filters.CharFilter(method='filter_search')
    minPrice = filters.NumberFilter(field_name="price", lookup_expr='gte')
    maxPrice = filters.NumberFilter(field_name="price", lookup_expr='lte')
    colors = filters.CharFilter(method='filter_colors')
    materials = filters.CharFilter(method='filter_materials')
    
    class Meta:
        model = Product
        fields = ['category', 'categoryName', 'minPrice', 'maxPrice', 'colors', 'materials']

    def filter_search(self, queryset, name, value):
        return queryset.filter(
            models.Q(name__icontains=value) | 
            models.Q(description__icontains=value)
        )

    def filter_colors(self, queryset, name, value):
        # Expecting comma separated values: "Red,Blue"
        colors = [c.strip() for c in value.split(',')]
        # This assumes colors is a JSON list field
        # Using __contains logic for JSON fields in SQLite/Postgres
        # For SQLite, we might need a more complex query if it's a list
        # Simple icontains might work on the string representation or we use Q objects
        q_objects = models.Q()
        for color in colors:
            q_objects |= models.Q(colors__icontains=color)
        return queryset.filter(q_objects)

    def filter_materials(self, queryset, name, value):
        materials = [m.strip() for m in value.split(',')]
        q_objects = models.Q()
        for material in materials:
            q_objects |= models.Q(materials__icontains=material)
        return queryset.filter(q_objects)
