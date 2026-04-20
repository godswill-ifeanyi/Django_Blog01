from django.shortcuts import redirect, render
from .models import Blog, Comment
from .forms import CommentForm

# Create your views here.
def home(request):
    return render(request, 'home.html')

def blog_list(request):
    blogs = Blog.objects.all().order_by('-created_at')  # Get all blogs ordered by creation date
    carousel_blogs = blogs[:5]  # Get the last 5 blogs for the carousel
    return render(request, 'list.html', {'blogs': blogs, 'carousel_blogs': carousel_blogs})

def blog_detail(request, blog_id):
    blog = Blog.objects.get(id=blog_id)
    comments = Comment.objects.filter(blog=blog)

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.blog = blog
            comment.save()

            return redirect('blog_detail', blog_id=blog.id)
    else:
        form = CommentForm()
    return render(request, 'detail.html', {'blog': blog, 'comments': comments, 'form': form})

def like_blog(request, blog_id):
    blog = Blog.objects.get(id=blog_id)
    blog.likes += 1
    blog.save()
    return redirect('blog_detail', blog_id=blog.id)

def search_blog(request):
    query = request.GET.get('q')
    if query:
        blogs = Blog.objects.filter(title__icontains=query)
    else:
        blogs = Blog.objects.all()
    return render(request, 'search.html', {'blogs': blogs, 'query': query})