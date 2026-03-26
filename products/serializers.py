from rest_framework import serializers

from .models import Product
from .services.product_service import ProductService


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "name", "description", "price", "is_active", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than zero.")
        return value

    def create(self, validated_data):
        user = self.context["request"].user
        return ProductService.create_product(owner=user, **validated_data)

    def update(self, instance, validated_data):
        return ProductService.update_product(instance, **validated_data)