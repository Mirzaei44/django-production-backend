import random
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from faker import Faker

from products.models import Product

User = get_user_model()


class Command(BaseCommand):
    help = "Seed fake products"

    def add_arguments(self, parser):
        parser.add_argument("--count", type=int, default=20)

    def handle(self, *args, **options):
        fake = Faker()
        count = options["count"]

        user, _ = User.objects.get_or_create(
            email="seeduser@example.com",
            defaults={
                "is_active": True,
            },
        )
        user.set_password("StrongPass123")
        user.save()

        created_count = 0

        for _ in range(count):
            Product.objects.create(
                owner=user,
                name=fake.unique.word().title() + f" {random.randint(1, 999)}",
                description=fake.text(max_nb_chars=120),
                price=Decimal(str(round(random.uniform(10, 5000), 2))),
                is_active=True,
            )
            created_count += 1

        self.stdout.write(
            self.style.SUCCESS(f"Successfully created {created_count} fake products.")
        )