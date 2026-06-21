from django.urls import path
from .views import ProductList, buy_product, callback_view

urlpatterns = [
    path('', ProductList.as_view(),name="product-list"),
    path('buy/<int:id>',buy_product, name="buy-product"),
    path('callback/',callback_view, name="call-back")
]

