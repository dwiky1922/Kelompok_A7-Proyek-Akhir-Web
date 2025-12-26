# blog/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('berita/', views.post_list, name='post_list'),

    # Berita (CRUD)
    path('berita/', views.post_list, name='post_list'),
    path('berita/post/<int:pk>/', views.post_detail, name='post_detail'),
    path('berita/post/new/', views.post_new, name='post_new'),
    path('berita/post/<int:pk>/edit/', views.post_edit, name='post_edit'),
    path('berita/post/<int:pk>/comment/', views.add_comment_to_post, name='add_comment_to_post'),
    path('berita/post/<int:pk>/delete/', views.post_delete, name='post_delete'),
]