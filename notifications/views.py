from rest_framework import viewsets, permissions
from .models import Notification
from .serializers import NotificationSerializer
from orders.views import IsSuperAdmin

class NotificationViewSet(viewsets.ModelViewSet):
    permission_classes = [IsSuperAdmin]
    queryset = Notification.objects.all().order_by('-created_at')
    serializer_class = NotificationSerializer
