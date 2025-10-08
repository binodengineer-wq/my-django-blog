from django.urls import path
from . import views

urlpatterns = [
    path("", views.display_todo_form, name="display_todo_form"),
]