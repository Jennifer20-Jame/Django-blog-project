from django.shortcuts import render, get_object_or_404, redirect
from .models import Post 
from .forms import BlogForm

def home(request):
     """Return the list of blogposts"""
     Blogs = Post.objects.all()
     context = {'posts': Blogs}
     return render(request, template_name='blogs/home.html', context=context)

def blog_detail(request, blog_id):
     """Detail of a Blog Post"""
     Blogs = get_object_or_404(Post, id=blog_id)
     context = {'post': Blogs}
     return render(request, template_name= 'Blogs/blog_detail.html', context=context)

def create_blog(request):
     """Create a blog post"""
     if request.method == 'POST':
          form = BlogForm(data=request.POST)
          if form.is_valid():
               new_post = form.save(commit=False)
               new_post.author = request.user
               new_post.save()
               return redirect('home')
     else:
          form = BlogForm()
     
     context = {'form': form}
     return render(request, template_name='Blogs/create_blog.html', context=context)

def update_blog(request, blog_id):
     """Updating a blog"""
     Blogs = get_object_or_404(Post, id=blog_id)
     if request.method == 'POST':
          form = BlogForm(data=request.POST, instance=Blogs)
          if form.is_valid():
               edited_post = form.save(commit=False)
               edited_post.author = request.user.username
               edited_post.save()
               return redirect('home')
     else:
          form = BlogForm(instance=Blogs)

     context = {'form':form}
     return render(request, template_name='Blogs/update_blog.html', context=context)

def delete_blog(request, blog_id):
     """Delete a blog"""
     blog = get_object_or_404(Post, id=blog_id)
     if request.method == 'POST':
          blog.delete()
          return redirect('home')
     else:
          context ={'post': blog}
          return render(request, template_name='Blogs/delete_blog.html', context=context)
     


          


