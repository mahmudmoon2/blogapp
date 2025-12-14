from django.shortcuts import render , redirect
from . models import Blog
from . forms import blogForm
# Create your views here.

def homePage(request) :
    blogs = Blog.objects.all()
    context = {
        "blogs" : blogs,
    }
    return render(request , 'index.html' , context) 

def create (request) :
    # blog_form = blogForm()
    if request.method == 'POST':
        blog_form = blogForm(request.POST)
        if blog_form.is_valid():
            blog_form.save()
            return redirect("/")
    else:
        blog_form = blogForm()
    
    context = {
        "form" : blog_form,
    }
    return render (request , 'blog_form.html' , context)

def update (request , id) :
    specific_blog = Blog.objects.get(id = id)
    if request.method == 'POST':
        blog_form = blogForm(request.POST , instance=specific_blog)
        if blog_form.is_valid():
            blog_form.save()
            return redirect("/")
    else:
        blog_form = blogForm(instance=specific_blog)
    
    context = {
        "form" : blog_form,
    }
    return render (request , 'blog_form.html' , context)

def delete (request , id) :
    specific_blog = Blog.objects.get(id = id)
    specific_blog.delete()
    return redirect ("/")