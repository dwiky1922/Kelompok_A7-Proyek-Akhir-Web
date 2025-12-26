# blog/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.db.models import Q

from .models import Post
from .forms import PostForm, CommentForm


# =========================
# HOME (HALAMAN UTAMA)
# =========================
def home(request):
    featured_posts = Post.objects.filter(
        published_date__isnull=False
    ).order_by('-published_date')[:5]

    return render(request, 'blog/home.html', {
        'featured_posts': featured_posts
    })


# =========================
# ABOUT
# =========================
def about(request):
    return render(request, 'blog/about.html')


# =========================
# LIST BERITA + SEARCH
# =========================
def post_list(request):
    query = request.GET.get('q')

    posts = Post.objects.filter(
        published_date__isnull=False
    ).order_by('-published_date')

    if query:
        posts = posts.filter(
            Q(title__icontains=query) |
            Q(text__icontains=query)
        )

    return render(request, 'blog/post_list.html', {
        'posts': posts,
        'query': query
    })


# =========================
# DETAIL BERITA
# =========================
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/post_detail.html', {'post': post})


# =========================
# TAMBAH BERITA
# =========================
@login_required
def post_new(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.published_date = timezone.now()
            post.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm()

    return render(request, 'blog/post_edit.html', {'form': form})


# =========================
# EDIT BERITA
# =========================
@login_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.published_date = timezone.now()
            post.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm(instance=post)

    return render(request, 'blog/post_edit.html', {'form': form})


# =========================
# HAPUS BERITA
# =========================
@login_required
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == "POST":
        post.delete()
        return redirect('post_list')

    return render(request, 'blog/post_confirm_delete.html', {'post': post})


# =========================
# KOMENTAR
# =========================
def add_comment_to_post(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = CommentForm()

    return render(request, 'blog/add_comment_to_post.html', {'form': form})


# =========================
# LOGOUT
# =========================
def custom_logout(request):
    logout(request)
    return redirect('home')
