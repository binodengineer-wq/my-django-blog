from django.urls import path
from . import views

urlpatterns=[
    path("", views.index, name="blog_index"),
    path("blogs/", views.blogs, name="blogs"),
    path("blog/<int:pk>/", views.blog_detail, name="blog_detail"),
    path("greeting/", views.greeting_view, name="greeting"),
    
]