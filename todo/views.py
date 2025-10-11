from django.shortcuts import render, HttpResponse, redirect, get_object_or_404
from django.utils import timezone
from .models import Todo
from .forms import TodoForm
from django.contrib.auth.decorators import login_required
# Create your views here.
@login_required
def display_todo_form(request):
    
    if not request.user:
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

        #Fetch todos to populate in dashboard
        todos = Todo.objects.order_by('-created_at')

        context = {
                'form' : form,
                'todos' : todos
            }
        #added todos in dashboard with "todos"
        return render(request, 'todo/todo-form.html', context)
    else:
        return redirect('accounts:dashboard')

@login_required
def detail_todo(request, id):
    todo = get_object_or_404(Todo, pk=id)
    
    return render(request, 'todo/detail.html', {'todo':todo})

@login_required
def display_all(request):
    todo = Todo.objects.order_by('-created_at')
    return render(request, 'todo/todo-all.html', {'todo':todo})

    
    