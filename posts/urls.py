from posts.views import (
    all_posts,
    all_categories,
    cat_posts,
    all_authors,
    #aut_posts,
    #customer_list,
    posts_all,
    posts_create,
    posts_details,
    posts_update,
    posts_delete,
    post_completed,
    post_pending,
)
from django.urls import path

urlpatterns = [

    path('all-posts/<int:id>/', all_posts, name='all-posts'),
    path('categories/', all_categories, name='categories'),
    path('cat-posts/<int:id>/', cat_posts, name='cat-posts'),
    #path('aut-posts/<int:id>/', aut_posts, name='aut-posts'),
    path('all-authors/', all_authors, name='all-authors'),
    #path('customers/', customer_list, name='customer_list'),

    path('posts-all/', posts_all, name='posts-all'),
    path('create/', posts_create, name='create'),
    path('details/<int:id>/', posts_details, name='details'),
    path('update/<int:id>/', posts_update, name='update'),
    path('delete/<int:id>', posts_delete, name='delete'),

    path('post_completed/<int:id>', post_completed, name='post-completed'),
    path('post_pending/<int:id>', post_pending, name='post-pending'),

]











