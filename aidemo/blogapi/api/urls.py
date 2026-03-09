from django.urls import path
from . import views

urlpatterns = [
    path("orders/", views.CarPartOrderListCreate.as_view(), name="order-list-create"),
    path("orders/<int:pk>",
         views.CarPartOrderRetrieveUpdateDestroy.as_view(),
         name="order-update"),
]