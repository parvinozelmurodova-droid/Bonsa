from django.shortcuts import get_object_or_404,render
from .models import Post

def posts(request):
    posts=Post.objects.all()
    return render(request,'pages/posts/posts.html',{'posts':posts})


def post_detail(request, slug):
    post=get_object_or_404(Post,slug=slug)
    return render(request,'pages/posts/post_detail.html',{'post':post})














