from rest_framework import viewsets, filters, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer
from .filters import ProductFilter
from orders.views import IsSuperAdmin

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsSuperAdmin()]
        return [permissions.AllowAny()]

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = ProductFilter
    search_fields = ['name', 'description']
    ordering_fields = ['price', 'rating', 'created_at']

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsSuperAdmin()]
        return [permissions.AllowAny()]

    def get_queryset(self):
        queryset = super().get_queryset()
        sort = self.request.query_params.get('sort')
        if sort == 'low':
            queryset = queryset.order_by('price')
        elif sort == 'high':
            queryset = queryset.order_by('-price')
        elif sort == 'rating':
            queryset = queryset.order_by('-rating')
        elif sort == 'featured':
            queryset = queryset.order_by('-created_at') # Placeholder for featured
        return queryset

class AdminInventoryView(APIView):
    permission_classes = [IsSuperAdmin]
    def get(self, request):
        products = Product.objects.all()
        inventory = []
        for p in products:
            inventory.append({
                "id": p.id,
                "name": p.name,
                "sizes": p.sizes,
                "stock": 100, # Placeholder stock tracking
            })
        return Response(inventory)

class AdminWarehouseView(APIView):
    permission_classes = [IsSuperAdmin]
    def get(self, request):
        return Response({"message": "Logistics and storage tracking data"})
