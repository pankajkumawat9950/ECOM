from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Setting
from orders.views import IsSuperAdmin

class AdminSettingsView(APIView):
    permission_classes = [IsSuperAdmin]
    
    def get(self, request):
        settings = Setting.objects.all()
        return Response({s.key: s.value for s in settings})

    def patch(self, request):
        for key, value in request.data.items():
            Setting.objects.update_or_create(key=key, defaults={'value': value})
        return Response({"message": "Settings updated"})
