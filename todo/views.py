from django.shortcuts import render, HttpResponse, redirect
from django.utils import timezone
from .models import Todo
from .forms import TodoForm
# Create your views here.
def display_todo_form(request):
    
    if request.method == "POST":
        #if form submitted
        form = TodoForm(request.POST)

        if form.is_valid():
            todo = form.save(commit=False)
            #Only set completed_at if the todo is marked as completed
            if todo.completed:
                todo.completed_at = timezone.now()
            else:
                todo.completed_at = None    
            todo.save()
            return redirect('todo:display_todo_form')
            
    else:    
        form = TodoForm()

    #Fetch todos 
    todos = Todo.objects.order_by('-created_at')

    context = {
            'form' : form,
            'todos' : todos
        }
    return render(request, 'todo/todo-form.html', context)

    
    