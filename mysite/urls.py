"""
URL configuration for mysite project.
"""
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from blog import views as blog_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    path('tinymce/', include('tinymce.urls')),

    # Auth (untuk CRUD berita: tambah/edit)
    path('accounts/login/', auth_views.LoginView.as_view(), name='login'),
    path('accounts/logout/', blog_views.custom_logout, name='logout'),

    # Website Prodi (Landing, About, Berita)
    path('', include('blog.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
