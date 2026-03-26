from django.shortcuts import get_object_or_404

from products.models import Product
from products.tasks import log_product_created


class ProductService:
    @staticmethod
    def create_product(owner, **data):
        product = Product.objects.create(owner=owner, **data)
        log_product_created.delay(product.id, product.name)
        return product

    @staticmethod
    def list_products():
        return Product.objects.all()

    @staticmethod
    def get_product_by_id(product_id):
        return get_object_or_404(Product, id=product_id)

    @staticmethod
    def update_product(instance, **data):
        for attr, value in data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance

    @staticmethod
    def delete_product(instance):
        instance.delete()