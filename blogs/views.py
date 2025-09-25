from django.shortcuts import render, get_object_or_404
from .models import Blogs




# Create your views here.
def index(request):
    blog_posts = Blogs.objects.all().order_by('-created_at')
    context = {
        'blogs' : blog_posts
    }
    return render(request, 'base.html', context)

def blogs(request):
    return render(request, 'blog/list.html')

def blog_detail(request, pk):
    blog = get_object_or_404(Blogs, pk=pk)
    return render(request, 'blog/list.html', {'blog':blog})
def greeting_view(request):
    context = {
        'name': 'Binod',
        'age' : 39,
        'city': 'Dapcha'
    }
    return render(request, 'greeting.html', context)