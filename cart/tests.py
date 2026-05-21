from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from products.models import Product, Category
from cart.models import CartItem

User = get_user_model()

class CartTests(APITestCase):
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

    def test_add_to_cart(self):
        url = reverse('cart-list')
        data = {
            'product_id': str(self.product.id),
            'size': '7',
            'quantity': 1
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(CartItem.objects.count(), 1)

    def test_cart_summary(self):
        CartItem.objects.create(user=self.user, product=self.product, size='7', quantity=2)
        url = reverse('cart-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['summary']['subtotal'], 2000.00)
        self.assertEqual(response.data['summary']['shipping'], 250) # Under 5000

    def test_checkout(self):
        CartItem.objects.create(user=self.user, product=self.product, size='7', quantity=1)
        url = reverse('cart-checkout')
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('order_id', response.data)
        self.assertEqual(CartItem.objects.count(), 0)
