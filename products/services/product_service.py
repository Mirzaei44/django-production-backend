from django.core.cache import cache
from django.shortcuts import get_object_or_404

from products.models import Product
from products.tasks import log_product_created


class ProductService:
    PRODUCT_LIST_CACHE_KEY = "product_list"

    @staticmethod
    def create_product(owner, **data):
        product = Product.objects.create(owner=owner, **data)
        cache.delete(ProductService.PRODUCT_LIST_CACHE_KEY)
        log_product_created.delay(product.id, product.name)
        return product

    @staticmethod
    def list_products():
        cached_products = cache.get(ProductService.PRODUCT_LIST_CACHE_KEY)
        if cached_products is not None:
            return cached_products

        queryset = Product.objects.all()
        cache.set(ProductService.PRODUCT_LIST_CACHE_KEY, queryset, timeout=60)
        return queryset

    @staticmethod
    def get_product_by_id(product_id):
        return get_object_or_404(Product, id=product_id)

    @staticmethod
    def update_product(instance, **data):
        for attr, value in data.items():
            setattr(instance, attr, value)
        instance.save()
        cache.delete(ProductService.PRODUCT_LIST_CACHE_KEY)
        return instance

    @staticmethod
    def delete_product(instance):
        instance.delete()
        cache.delete(ProductService.PRODUCT_LIST_CACHE_KEY)