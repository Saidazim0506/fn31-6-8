from django.urls import path
from .views import index, blog, detail, blog_detail

urlpatterns = [
    path('', index, name="index"),
    path('blog/', blog, name="blog"),
    path('detail/', detail, name="detail"),
    path('blog_detail/', blog_detail, name="blog_detail")
]