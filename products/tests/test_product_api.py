import pytest
from rest_framework.test import APIClient

from products.tests.factories import ProductFactory
from users.tests.factories import UserFactory


@pytest.mark.django_db
class TestProductAPI:
    def setup_method(self):
        self.client = APIClient()

    def authenticate(self, user):
        self.client.force_authenticate(user=user)

    def test_list_products(self):
        ProductFactory.create_batch(3)

        user = UserFactory()
        self.authenticate(user)

        response = self.client.get("/api/v1/products/")

        assert response.status_code == 200
        assert response.data["count"] == 3

    def test_create_product_success(self):
        user = UserFactory()
        self.authenticate(user)

        payload = {
            "name": "Gaming Mouse",
            "description": "RGB mouse",
            "price": "150.00",
            "is_active": True,
        }

        response = self.client.post("/api/v1/products/", payload, format="json")

        assert response.status_code == 201
        assert response.data["name"] == payload["name"]
        assert response.data["price"] == payload["price"]

    def test_create_product_invalid_price(self):
        user = UserFactory()
        self.authenticate(user)

        payload = {
            "name": "ab",
            "description": "bad payload",
            "price": "0",
            "is_active": True,
        }

        response = self.client.post("/api/v1/products/", payload, format="json")

        assert response.status_code == 400
        assert response.data["success"] is False
        assert "errors" in response.data

    def test_owner_can_update_own_product(self):
        user = UserFactory()
        product = ProductFactory(owner=user)

        self.authenticate(user)

        response = self.client.patch(
            f"/api/v1/products/{product.id}/",
            {"name": "Updated Product", "price": "250.00"},
            format="json",
        )

        assert response.status_code == 200
        assert response.data["name"] == "Updated Product"

    def test_non_owner_cannot_update_product(self):
        owner = UserFactory()
        another_user = UserFactory()
        product = ProductFactory(owner=owner)

        self.authenticate(another_user)

        response = self.client.patch(
            f"/api/v1/products/{product.id}/",
            {"name": "Hacked Name"},
            format="json",
        )

        assert response.status_code == 403