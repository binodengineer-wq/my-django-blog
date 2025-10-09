from django import forms
from .models import Todo

class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ['title', 'description', 'completed']
        labels = {
            'title': 'Todo Title',
            'description': 'Description',
            'completed' : 'Mark as completed'
        }

        #Don't show completed by default, Todo is future work so the completed should be displayed only if user try to update
        # 
        #  