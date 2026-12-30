
from django.contrib import admin
from django.urls import path, include
from django.views.generic.base import RedirectView

urlpatterns = [
    path("admin/", admin.site.urls),

    # Open dashboard when someone visits the root URL
    path(
        "",
        RedirectView.as_view(
            url="/dashboard/",
            permanent=False
        ),
        name="home"
    ),

    path("dashboard/", include("sales_dashboard.urls")),
]


]
