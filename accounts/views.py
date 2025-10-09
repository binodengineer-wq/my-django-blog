from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# Create your views here.

#Home page
def home(request):
    return render(request, 'accounts/home.html')

#Register page
def register(request):
    return render(request, 'accounts/register.html')

#Login Page
def login_view(request):
    return render(request, 'accounts/login.html')

#Logout Page
def logout_view(request):
    return redirect('accounts:home')

#Dashboard (only for logged-in users)
@login_required
def dashboard(request):
    return render(request, 'accounts/dashboard.html')
