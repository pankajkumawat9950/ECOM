from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from products.models import Product, Category
from wishlist.models import WishlistItem

User = get_user_model()

class WishlistTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(email='test@example.com', password='password123', first_name='Test', last_name='User')
        self.client.force_authenticate(user=self.user)
        self.category = Category.objects.create(name="Jewelry")
        self.product = Product.objects.create(
            name="Gold Ring",
            price=1000.00,
            category=self.category,
            description="Beautiful gold ring",
            main_image="products/main/test.jpg"
        )

    def test_add_to_wishlist_via_post(self):
        url = reverse('wishlist-list')
        data = {
            'product_id': str(self.product.id)
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(WishlistItem.objects.count(), 1)

    def test_toggle_wishlist(self):
        url = reverse('wishlist-toggle', kwargs={'product_id': str(self.product.id)})
        # Add
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(WishlistItem.objects.count(), 1)
        # Remove
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(WishlistItem.objects.count(), 0)
