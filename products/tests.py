from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Category, Product
import uuid

class ProductTests(APITestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Jewelry")
        self.product = Product.objects.create(
            name="Gold Ring",
            price=1000.00,
            category=self.category,
            description="Beautiful gold ring",
            main_image="products/main/test.jpg"
        )

    def test_get_products(self):
        url = reverse('products-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_filter_products_by_category(self):
        url = reverse('products-list')
        response = self.client.get(url, {'category': self.category.id})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_sort_products(self):
        Product.objects.create(
            name="Silver Ring",
            price=500.00,
            category=self.category,
            description="Beautiful silver ring",
            main_image="products/main/test2.jpg"
        )
        url = reverse('products-list')
        
        # Test low to high
        response = self.client.get(url, {'sort': 'low'})
        self.assertEqual(response.data[0]['name'], "Silver Ring")
        
        # Test high to low
        response = self.client.get(url, {'sort': 'high'})
        self.assertEqual(response.data[0]['name'], "Gold Ring")
