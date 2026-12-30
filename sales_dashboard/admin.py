from django.contrib import admin
from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "amount",
        "category",
        "created_at",
    )

    list_filter = ("category", "created_at")

    ordering = ("-created_at",)