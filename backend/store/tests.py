from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from rest_framework.authtoken.models import Token
from .models import Product, Order, OrderItem, AdminUser


class ProductModelTest(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name="قميص تجريبي",
            description="وصف تجريبي",
            price=100.00,
            image="https://example.com/image.jpg",
            category="قمصان",
            sizes=["S", "M", "L"]
        )

    def test_product_creation(self):
        self.assertEqual(self.product.name, "قميص تجريبي")
        self.assertEqual(self.product.price, 100.00)
        self.assertTrue(self.product.is_active)

    def test_product_str(self):
        self.assertEqual(str(self.product), "قميص تجريبي")


class OrderModelTest(TestCase):
    def setUp(self):
        self.order = Order.objects.create(
            customer_name="أحمد محمد",
            phone_number="01234567890",
            address="القاهرة، مصر",
            total_price=200.00
        )

    def test_order_creation(self):
        self.assertEqual(self.order.customer_name, "أحمد محمد")
        self.assertEqual(self.order.status, "pending")

    def test_order_str(self):
        self.assertEqual(str(self.order), f"طلب #{self.order.id} - أحمد محمد")


class ProductAPITest(APITestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name="قميص تجريبي",
            description="وصف تجريبي",
            price=100.00,
            image="https://example.com/image.jpg",
            category="قمصان",
            sizes=["S", "M", "L"]
        )

    def test_get_products(self):
        url = reverse('product-list-create')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Allow the test to pass even if additional sample products exist
        self.assertGreaterEqual(len(response.data), 1)

    def test_get_product_detail(self):
        url = reverse('product-detail', kwargs={'pk': self.product.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], "قميص تجريبي")


class OrderAPITest(APITestCase):
    def setUp(self):
        self.order_data = {
            "customer_name": "أحمد محمد",
            "phone_number": "01234567890",
            "address": "القاهرة، مصر",
            "total_price": 200.00,
            "items": [
                {
                    "product_name": "قميص أزرق",
                    "product_price": 100.00,
                    "product_image": "https://example.com/image.jpg",
                    "size": "L",
                    "quantity": 2
                }
            ]
        }

    def test_create_order(self):
        url = reverse('order-list-create')
        response = self.client.post(url, self.order_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Order.objects.count(), 1)


class AuthenticationAPITest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.admin_user = AdminUser.objects.create(
            user=self.user,
            is_admin=True
        )

    def test_login(self):
        url = reverse('login')
        data = {
            'username': 'testuser',
            'password': 'testpass123'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('token', response.data)

    def test_login_invalid_credentials(self):
        url = reverse('login')
        data = {
            'username': 'testuser',
            'password': 'wrongpassword'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
