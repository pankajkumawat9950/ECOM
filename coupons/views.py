from rest_framework import viewsets
from .models import Coupon
from .serializers import CouponSerializer
from orders.views import IsSuperAdmin

class CouponViewSet(viewsets.ModelViewSet):
    permission_classes = [IsSuperAdmin]
    queryset = Coupon.objects.all()
    serializer_class = CouponSerializer
