from django.urls import path
from . import views
app_name = "todo"
urlpatterns = [
    path("", views.display_todo_form, name="display_todo_form"),
    path('<int:id>/', views.detail_todo, name='detail_todo'),
    path('all/', views.display_all, name='display_all'),
]