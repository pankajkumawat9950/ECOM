from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from accounts.views import SignupView, MeView, AdminCustomerViewSet, AdminRoleViewSet
from products.views import CategoryViewSet, ProductViewSet, AdminInventoryView, AdminWarehouseView
from cart.views import CartViewSet
from wishlist.views import WishlistViewSet
from orders.views import OrderViewSet
from reviews.views import ReviewViewSet
from coupons.views import CouponViewSet
from shipping.views import ShippingViewSet, ReturnViewSet
from analytics.views import AdminStatsView, AdminAnalyticsView
from notifications.views import NotificationViewSet
from settings_app.views import AdminSettingsView

# Storefront Router
router = DefaultRouter()
router.register(r'categories', CategoryViewSet, basename='categories')
router.register(r'products', ProductViewSet, basename='products')
router.register(r'cart', CartViewSet, basename='cart')
router.register(r'wishlist', WishlistViewSet, basename='wishlist')

# Admin Router (for CRUD operations)
admin_router = DefaultRouter()
admin_router.register(r'products', ProductViewSet, basename='admin-products')
admin_router.register(r'categories', CategoryViewSet, basename='admin-categories')
admin_router.register(r'orders', OrderViewSet, basename='admin-orders')
admin_router.register(r'coupons', CouponViewSet, basename='admin-coupons')
admin_router.register(r'shipping', ShippingViewSet, basename='admin-shipping')
admin_router.register(r'returns', ReturnViewSet, basename='admin-returns')
admin_router.register(r'reviews', ReviewViewSet, basename='admin-reviews')
admin_router.register(r'customers', AdminCustomerViewSet, basename='admin-customers')
admin_router.register(r'roles', AdminRoleViewSet, basename='admin-roles')
admin_router.register(r'notifications', NotificationViewSet, basename='admin-notifications')

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Auth
    path('api/auth/signup', SignupView.as_view(), name='signup'),
    path('api/auth/login', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/token/refresh', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/auth/me', MeView.as_view(), name='me'),

    # Storefront
    path('api/', include(router.urls)),

    # Admin API
    path('api/admin/stats', AdminStatsView.as_view(), name='admin-stats'),
    path('api/admin/analytics', AdminAnalyticsView.as_view(), name='admin-analytics'),
    path('api/admin/inventory', AdminInventoryView.as_view(), name='admin-inventory'),
    path('api/admin/warehouse', AdminWarehouseView.as_view(), name='admin-warehouse'),
    path('api/admin/settings', AdminSettingsView.as_view(), name='admin-settings'),
    path('api/admin/', include(admin_router.urls)),
]

from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
