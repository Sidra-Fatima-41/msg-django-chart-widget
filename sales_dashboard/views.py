from datetime import timedelta

from django.http import JsonResponse
from django.shortcuts import render
from django.utils import timezone
from django.db.models import Sum, Count
from django.db.models.functions import TruncMonth

from .models import Order
from .forms import DashboardRangeForm


def dashboard(request):
    return render(request, "sales_dashboard/dashboard.html")


def sales_data(request):

    form = DashboardRangeForm({
        "months": request.GET.get("months", 6)
    })

    if not form.is_valid():
        return JsonResponse(
            {"error": "Invalid date range. Choose 3, 6 or 12 months."},
            status=400
        )

    months = form.cleaned_data["months"]

    now = timezone.now()

    # Calculate the beginning of the selected calendar period.
    current_month = now.replace(day=1, hour=0, minute=0,
                                second=0, microsecond=0)

    month_index = current_month.year * 12 + current_month.month - months
    start_year, start_month_index = divmod(month_index, 12)
    start_date = current_month.replace(
        year=start_year,
        month=start_month_index + 1
    )

    orders = Order.objects.filter(
        created_at__gte=start_date,
        created_at__lte=now
    )

    totals = orders.aggregate(
        revenue=Sum("amount"),
        order_count=Count("id")
    )

    monthly_sales = (
        orders
        .annotate(month=TruncMonth("created_at"))
        .values("month")
        .annotate(
            revenue=Sum("amount"),
            orders=Count("id")
        )
        .order_by("month")
    )

    category_sales = (
        orders
        .values("category")
        .annotate(
            revenue=Sum("amount"),
            orders=Count("id")
        )
        .order_by("-revenue")
    )

    data = {
        "months": months,
        "revenue": str(totals["revenue"] or 0),
        "total_orders": totals["order_count"],
        "monthly_sales": [
            {
                "month": item["month"].strftime("%b %Y"),
                "revenue": float(item["revenue"]),
                "orders": item["orders"]
            }
            for item in monthly_sales
        ],
        "category_sales": [
            {
                "category": item["category"],
                "revenue": float(item["revenue"]),
                "orders": item["orders"]
            }
            for item in category_sales
        ]
    }

    return JsonResponse(data)

