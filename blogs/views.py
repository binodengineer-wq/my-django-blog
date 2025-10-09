from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Blogs
from .forms import ContactForm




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

def display_contact_form(request):
    success_message = None #initializing success_message
    if request.method == 'POST':
        #user submitted the form
        form = ContactForm(request.POST)
        if form.is_valid():
            #process the data
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            #add success message
            messages.success(request, f"Thank you! Your message has been sent,  + {name}")

            #redirect to contact_success
            return redirect("blog:contact_success")
    else:
        #display from cause user has not submitted the form
        form = ContactForm()
    return render(request, "blog/contact.html", {
        "form": form,
        "success_message" : success_message
        })
def display_contact_success(request):
    #check if there's a success message
    storage = messages.get_messages(request)
    success_messages = [msg for msg in storage if 'success' in msg.tags]

    if not success_messages:
        #no success message found, redirect to contact form
        return redirect('blog:contact_form')
    #convert back to list so template can iterate
    messages_list = list(success_messages)
    context = {
        'messages': messages_list
    }
    return render(request, "blog/contact_success.html")
