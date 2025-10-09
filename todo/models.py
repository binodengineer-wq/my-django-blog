from django.db import models

# Create your models here.

class Todo(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()

    #Status Fields
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)

    #Created and updated
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title 
