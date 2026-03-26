from rest_framework import serializers

from orders.models import Order
from orders.services.order_service import OrderService


class OrderCreateSerializer(serializers.Serializer):
    product_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)

    def create(self, validated_data):
        user = self.context["request"].user
        return OrderService.create_order(
            user=user,
            product_id=validated_data["product_id"],
            quantity=validated_data["quantity"],
        )


class OrderSerializer(serializers.ModelSerializer):
    product_id = serializers.IntegerField(source="product.id", read_only=True)
    product_name = serializers.CharField(source="product.name", read_only=True)

    class Meta:
        model = Order
        fields = [
            "id",
            "product_id",
            "product_name",
            "quantity",
            "total_price",
            "status",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "product_id",
            "product_name",
            "total_price",
            "status",
            "created_at",
        ]