from products.models import Product


class ProductService:

    @staticmethod
    def create_product(owner, **data):
        return Product.objects.create(owner=owner, **data)

    @staticmethod
    def list_products():
        return Product.objects.filter(is_active=True)