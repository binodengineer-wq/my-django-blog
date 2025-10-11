from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from todo.models import Todo

# Create your views here.

#Home page
def home(request):
    if request.user:
        return redirect('accounts:dashboard')
    else:
        return render(request, 'accounts/home.html', {'user':user})

#Register page
def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        confirm = request.POST['confirm']

        #match both pass
        if password == confirm:
            try:
                User.objects.create_user(username=username, password=password)
                messages.success(request, 'Account created successfully')
                return redirect('accounts:login')
            except:
                messages.error(request, 'Username already exists!')
        else:
            messages.error(request, 'Passwords do not match')        

    
    return render(request, 'accounts/register.html')

#Login Page
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('accounts:dashboard')
        else:
            messages.error(request, "Invalid username or password")
    return render(request, 'accounts/login.html')

#Logout Page
def logout_view(request):
    logout(request)
    return redirect('accounts:home')

#Dashboard (only for logged-in users)
@login_required
def dashboard(request):
    todos = Todo.objects.order_by("-created_at")
    context = {
        'todos':todos,
    }
    return render(request, 'accounts/dashboard.html', context)
