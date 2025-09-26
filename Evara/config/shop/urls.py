from tkinter.font import names

from django.urls import path
from .views import index, detail, account, cart, checkout, compare, register, shop, wishlist

urlpatterns = [
    path('', index, name="index"),
    path('details/', detail, name="detail"),
    path('account/', account, name='account'),
    path('cart/', cart, name='cart'),
    path('checkout/', account, name='account'),
    path('compare/', compare, name='compare'),
    path('login-register/', register, name='register'),
    path('shop/', shop, name='shop'),
    path('wishlist/', wishlist, name='wishlist'),
]