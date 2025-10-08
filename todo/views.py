from django.shortcuts import render, HttpResponse, redirect
from django import forms
# Create your views here.
def display_todo_form(request):
    return HttpResponse("this is todo form")
    