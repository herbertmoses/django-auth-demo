from django.test import TestCase
from django.urls import reverse
from core.models import User
from django.contrib.auth.hashers import make_password
from core.models import Task


class LoginTestCase(TestCase):

    def setUp(self):
        self.user = User.objects.create(
            username="testuser",
            password=make_password("testpass123")
        )

    def test_login_success(self):
        response = self.client.post(
            reverse("login"),
            {
                "username": "testuser",
                "password": "testpass123"
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse("dashboard"))

    def test_login_fail(self):
        response = self.client.post(
            reverse("login"),
            {
                "username": "testuser",
                "password": "wrongpass"
            }
        )

        self.assertEqual(response.status_code, 200)

    def test_create_task(self):
            Task.objects.create(title="Test Task")
            count = Task.objects.count()
            self.assertEqual(count, 1)