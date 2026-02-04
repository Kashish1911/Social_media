from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Post, Profile, Comment
from django.views.decorators.http import require_POST


@login_required
def feed(request):
    posts = Post.objects.all().order_by('-created')
    if request.method == 'POST':
        Post.objects.create(author=request.user, content=request.POST['content'])
        return redirect('/')
    return render(request, 'feed.html', {'posts': posts})


@login_required
def like_post(request, id):
    post = get_object_or_404(Post, id=id)
    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)
    return redirect('/')

@login_required
@require_POST
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    text = request.POST.get('comment')

    if text:
        Comment.objects.create(
            post=post,
            user=request.user,
            text=text
        )

    return redirect('/')



@login_required
def profile(request, username):
    user = get_object_or_404(User, username=username)
    profile = Profile.objects.get(user=user)
    posts = Post.objects.filter(author=user)
    return render(request, 'profile.html', {'profile': profile, 'posts': posts})

@login_required
def follow(request, username):
        user = get_object_or_404(User, username=username)
        profile = Profile.objects.get(user=user)
        if request.user in profile.followers.all():
            profile.followers.remove(request.user)
        else:
            profile.followers.add(request.user)
        return redirect('profile', username=username)