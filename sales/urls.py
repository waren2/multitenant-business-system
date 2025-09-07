from django.urls import path
from . import views
app_name = "sales"
urlpatterns = [
    path("", views.sales_view, name="sales"),
    path("report/daily/", views.sales_daily_report, name="daily_report"),
    path("report/pdf/", views.sales_pdf, name="pdf"),
]
