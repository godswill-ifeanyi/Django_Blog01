from django import forms
from .models import Comment

class CommentForm(forms.ModelForm):
    """ Form for submitting comments on a blog post. """
    class Meta:
        model = Comment
        fields = ['author', 'email', 'body']
        widgets = {
            'author': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Your email'}),
            'body': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Your comment'}),
        }