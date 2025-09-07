from django.urls import path
from . import views
app_name = "order"
urlpatterns = [
    path("", views.order_list, name="list"),
    path("receive/<int:item_id>/", views.receive_item, name="receive_item"),
]
