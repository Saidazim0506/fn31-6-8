from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request, "app/index.html")

def blog(request):
    return render(request, "app/blog.html")

def detail(request):
    return render(request, "app/portfolio-details.html")

def blog_detail(request):
    return render(request, "app/blog-details.html")