from django.urls import path
from . import views


urlpatterns = [
    path('', views.feed, name='feed'),
    path('like/<int:id>/', views.like_post, name='like'),
    path('profile/<str:username>/', views.profile, name='profile'),
    path('follow/<str:username>/', views.follow, name='follow'),
    path('comment/<int:post_id>/', views.add_comment, name='add_comment'),
]
