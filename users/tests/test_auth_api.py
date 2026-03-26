import pytest
from rest_framework.test import APIClient

from users.tests.factories import UserFactory


@pytest.mark.django_db
class TestAuthAPI:
    def setup_method(self):
        self.client = APIClient()

    def test_register_user_success(self):
        payload = {
            "email": "newuser@example.com",
            "password": "StrongPass123",
        }

        response = self.client.post("/api/v1/auth/register/", payload, format="json")

        assert response.status_code == 201
        assert response.data["email"] == payload["email"]
        assert "password" not in response.data

    def test_login_user_success(self):
        UserFactory(email="loginuser@example.com", password="StrongPass123")

        payload = {
            "email": "loginuser@example.com",
            "password": "StrongPass123",
        }

        response = self.client.post("/api/v1/auth/login/", payload, format="json")

        assert response.status_code == 200
        assert "access" in response.data
        assert "refresh" in response.data

    def test_login_user_invalid_credentials(self):
        UserFactory(email="wrong@example.com", password="StrongPass123")

        payload = {
            "email": "wrong@example.com",
            "password": "WrongPass999",
        }

        response = self.client.post("/api/v1/auth/login/", payload, format="json")

        assert response.status_code == 401