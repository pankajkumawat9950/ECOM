from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum
from orders.models import Order
from accounts.models import User
from products.models import Product
from orders.views import IsSuperAdmin

class AdminStatsView(APIView):
    permission_classes = [IsSuperAdmin]
    def get(self, request):
        total_revenue = Order.objects.aggregate(Sum('total'))['total__sum'] or 0
        total_users = User.objects.filter(role='customer').count()
        total_products = Product.objects.count()
        total_orders = Order.objects.count()
        return Response({
            'totalRevenue': total_revenue,
            'totalUsers': total_users,
            'totalProducts': total_products,
            'totalOrders': total_orders
        })

class AdminAnalyticsView(APIView):
    permission_classes = [IsSuperAdmin]
    def get(self, request):
        return Response({'message': 'Detailed analytics data'})
