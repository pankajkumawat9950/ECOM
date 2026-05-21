from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model

User = get_user_model()

class AuthTests(APITestCase):
    def test_signup(self):
        url = reverse('signup')
        data = {
            'email': 'test@example.com',
            'password': 'testpassword123',
            'firstName': 'Test',
            'lastName': 'User'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 1)
        self.assertEqual(User.objects.get().email, 'test@example.com')

    def test_login(self):
        User.objects.create_user(email='test@example.com', password='testpassword123', first_name='Test', last_name='User')
        url = reverse('token_obtain_pair')
        data = {
            'email': 'test@example.com',
            'password': 'testpassword123'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)

class AdminTests(APITestCase):
    def setUp(self):
        self.admin_user = User.objects.create_superuser(email='admin@example.com', password='adminpassword', first_name='Admin', last_name='User')
        self.client.force_authenticate(user=self.admin_user)

    def test_create_admin_role(self):
        url = reverse('admin-roles-list')
        data = {
            'email': 'newadmin@example.com',
            'firstName': 'New',
            'lastName': 'Admin',
            'role': 'super_admin',
            'password': 'newadminpassword123'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        new_admin = User.objects.get(email='newadmin@example.com')
        self.assertEqual(new_admin.first_name, 'New')
        self.assertTrue(new_admin.has_usable_password())
