from django.db import models
from django.utils import timezone


class Order(models.Model):

    class Category(models.TextChoices):
        ELECTRONICS = "Electronics", "Electronics"
        CLOTHING = "Clothing", "Clothing"
        FOOD = "Food", "Food"
        BEAUTY = "Beauty", "Beauty"
        HOME = "Home", "Home"
        OTHER = "Other", "Other"

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    category = models.CharField(
        max_length=50,
        choices=Category.choices
    )

    created_at = models.DateTimeField(
        default=timezone.now
    )

    def __str__(self):
        return f"{self.category} - ₹{self.amount}"

