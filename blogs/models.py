from django.db import models

# Create your models here.

class Blogs(models.Model):
    blog_title = models.CharField(max_length=100)
    blog_description = models.TextField()
    content = models.TextField
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.blog_title
