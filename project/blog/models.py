from django.db import models
from ckeditor.fields import RichTextField

# Create your models here.
class Blog(models.Model):
    title = models.CharField(max_length=200)
    image = models.CharField(max_length=200)
    description = models.CharField(max_length=500)
    content = RichTextField()
    created_at = models.DateTimeField(auto_now_add=True)
    likes = models.PositiveIntegerField(default=0)

    """ String representation of the Blog model, showing the title of the blog."""
    def __str__(self):
        return self.title

class Comment(models.Model):
    blog = models.ForeignKey(Blog, related_name='comments', on_delete=models.CASCADE)
    author = models.CharField(max_length=100)
    email = models.EmailField(max_length=254)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    """ String representation of the Comment model, showing the author and the associated blog title."""
    def __str__(self):
        return f'Comment by {self.author} on {self.blog.title}'