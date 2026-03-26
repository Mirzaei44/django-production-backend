from rest_framework import serializers
from .models import Product
from .services.product_service import ProductService


class ProductSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product
        fields = ["id", "name", "description", "price", "is_active", "created_at"]

    def create(self, validated_data):
        user = self.context["request"].user
        return ProductService.create_product(owner=user, **validated_data)