from rest_framework.exceptions import ValidationError

from orders.models import Order
from orders.tasks import log_order_created
from products.models import Product


class OrderService:
    @staticmethod
    def list_orders_for_user(user):
        return (
            Order.objects
            .filter(user=user)
            .select_related("product", "user")
            .order_by("-created_at")
        )

    @staticmethod
    def create_order(user, product_id, quantity):
        if quantity <= 0:
            raise ValidationError({"quantity": "Quantity must be greater than zero."})

        product = Product.objects.filter(id=product_id).first()
        if not product:
            raise ValidationError({"product_id": "Product not found."})

        if not product.is_active:
            raise ValidationError({"product_id": "Inactive products cannot be ordered."})

        total_price = product.price * quantity

        order = Order.objects.create(
            user=user,
            product=product,
            quantity=quantity,
            total_price=total_price,
        )

        log_order_created.delay(order.id, user.id, product.id)
        return order