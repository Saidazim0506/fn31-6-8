from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request, "shop/index.html")

def detail(request):
    return render(request, "shop/details.html")

def account(request):
    return render(request, "shop/accounts.html")

def cart(request):
    return render(request, "shop/cart.html")

def checkout(request):
    return render(request, "shop/checkout.html")

def compare(request):
    return render(request, "shop/compare.html")

def register(request):
    return render(request, "shop/login-register.html")

def shop(request):
    return render(request, "shop/shop.html")

def wishlist(request):
    return render(request, "shop/wishlist.html")