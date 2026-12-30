
import random

from datetime import timedelta
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.utils import timezone

from sales_dashboard.models import Order


class Command(BaseCommand):

    help = "Generate one year of demo sales orders"

    def handle(self, *args, **options):

        categories = [
            "Electronics",
            "Clothing",
            "Food",
            "Beauty",
            "Home",
            "Other"
        ]

        Order.objects.all().delete()

        orders = []

        for _ in range(300):

            amount = Decimal(
                str(random.randint(200, 10000))
            )

            days_ago = random.randint(0, 364)

            created_at = (
                timezone.now() -
                timedelta(days=days_ago)
            )

            orders.append(
                Order(
                    amount=amount,
                    category=random.choice(categories),
                    created_at=created_at
                )
            )

        Order.objects.bulk_create(orders)

        self.stdout.write(
            self.style.SUCCESS(
                "Successfully generated 300 demo orders."
            )
        )
