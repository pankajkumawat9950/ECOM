from rest_framework import viewsets
from .models import ShippingZone, ReturnRequest
from .serializers import ShippingZoneSerializer, ReturnRequestSerializer
from orders.views import IsSuperAdmin

class ShippingViewSet(viewsets.ModelViewSet):
    permission_classes = [IsSuperAdmin]
    queryset = ShippingZone.objects.all()
    serializer_class = ShippingZoneSerializer

class ReturnViewSet(viewsets.ModelViewSet):
    permission_classes = [IsSuperAdmin]
    queryset = ReturnRequest.objects.all()
    serializer_class = ReturnRequestSerializer
