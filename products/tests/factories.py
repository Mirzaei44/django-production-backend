import factory

from products.models import Product
from users.tests.factories import UserFactory


class ProductFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Product

    owner = factory.SubFactory(UserFactory)
    name = factory.Sequence(lambda n: f"Product {n}")
    description = "Test description"
    price = "100.00"
    is_active = True