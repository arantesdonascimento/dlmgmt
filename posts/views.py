from django.contrib.contenttypes.models import ContentType
from django.shortcuts import (
    render,
    redirect,
    get_object_or_404,
)
from django.http import Http404
from django.contrib import messages
from urllib.parse import quote_plus
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

# Same App importing
from comments.forms import CommentForm
from comments.models import Comment
from .models import Post, Task, Category   #, Company
from .forms import PostForm
from user_info.models import Profile

from django.utils import timezone

from invoicemanager.models import Customer


# Function-Based views


# List all customers
#@login_required(login_url='login/')
#def customer_list(request):
#    customers = Customer.objects.all()
#    context = {
#        'title' : 'Customer List',
#        'customers' : customers,
#    }
#    return render(request, 'posts/post_create.html', context)


def all_posts(request, id):
    posts_list = Post.objects.filter(category__id=id)
    context = {'all_posts': posts_list}
    template = 'posts/posts_list.html'
    return render(request, template, context)

# all posts by category
def cat_posts(request, id):
    cat_posts_list = Post.objects.filter(category__id=id).order_by('-created')
    category_list = Category.objects.all().order_by('-id')
    posts_count = cat_posts_list.count()
    context = {
        'cat_posts': cat_posts_list,
        'all_categories': category_list,
        'posts_count': posts_count,
    }
    #template = 'posts/cat_posts_list.html'
    template = 'posts/category_list.html'
    return render(request, template, context)


# all posts by author
#def aut_posts(request):
#    aut_posts_list = Post.objects.all().order_by('-id')
#    authors_list = User.objects.all().order_by('-id')
#    posts_count = aut_posts_list.count()
#    context = {
#        'aut_posts': aut_posts_list,
#        'all_authors': authors_list,
#        'posts_count': posts_count,
#    }
#    template = 'posts/author_list.html'
#    return render(request, template, context)



def all_categories(request):
    category_list = Category.objects.all().order_by('-id')
    context = {'all_categories': category_list}
    template = 'posts/category_list.html'
    return render(request, template, context)


def all_authors(request):
    authors_list = User.objects.all().order_by('-id')
    context = {'all_authors': authors_list}
    template = 'posts/author_list.html'
    return render(request, template, context)


def posts_all(request):
    posts_list_all = Post.objects.all().order_by('-created')
    context = {'posts_all': posts_list_all}
    template = 'posts/posts_list_all.html'
    return render(request, template, context)


@login_required
def posts_create(request):
    """Creating Posts using model form"""
    try:
        profile = Profile.objects.get(user = request.user)
        posts = Post.objects.filter(user__profile_name = profile.profile_name)
        #titles = Post.objects.values_list('task', flat=True).order_by('task')
        titles = Task.objects.all().order_by('-id')

        form = PostForm(request.POST or None, request.FILES or None)
        if form.is_valid():
            instance = form.save(commit=False)
            instance.user = profile
            instance.save()
            #messages.success(request, 'Created Successfully ! Pending For Admin Approval...', extra_tags='html_safe')
            messages.success(request, 'Sikeresen letrehozva !', extra_tags='html_safe')
            return redirect('details', id=instance.id)
        context = {
            'form': form,
            'posts': posts,
            'titles': titles,
        }
        template = 'posts/post_create.html'
        return render(request, template, context)
    except:
        return redirect('profile')


def posts_details(request, id=None):
    """Displaying single item"""
    instance = Post.objects.get(id=id)
    posts = Post.objects.filter(user__profile_name=instance.user.profile_name)
    share_string = quote_plus(instance.content)

    form = CommentForm(request.POST or None)
    comments = instance.comments

    context = {
        'task': instance.task,
        'instance': instance,
        'share_string': share_string,
        'comments': comments,
        'comment_form': CommentForm(),
        'posts': posts,
    }
    if form.is_valid():
        print('working')
        comment = form.save(commit=False)
        comment.content_type = instance.get_content_type
        comment.object_id = instance.id
        try:
            comment.name = request.user
        except:
            return redirect('signup')
        c_type = comment.content_type
        comment.content_type = ContentType.objects.get(model=c_type)
        parent_obj = None
        try:
            parent_id = int(request.POST.get("parent_id"))
        except:
            parent_id = None

        if parent_id:
            parent_qs = Comment.objects.filter(id=parent_id)
            if parent_qs.exists() and parent_qs.count() == 1:
                parent_obj = parent_qs.first()
        comment.parent = parent_obj
        comment.save()
        template = 'posts/post_details.html'
        return render(request, template, context)

    template = 'posts/post_details.html'
    return render(request, template, context)


@login_required
def posts_update(request, id=None):
    """Updating individual item"""
    instance = get_object_or_404(Post, id=id)
    form = PostForm(request.POST or None, request.FILES or None,
                    instance=instance)
    if request.user.username == instance.user.user.username:
        if form.is_valid():
            instance = form.save(commit=False)
            #instance.draft = True
            instance.draft = False
            instance.save()
            #messages.success(request, 'Updated Successfully ! Pending For Admin Approval...', extra_tags='html_safe')
            messages.success(request, 'Updated Successfully !', extra_tags='html_safe')
            return redirect('details', instance.id)
    else:
        raise Http404
    context = {
        'task': instance.task,
        'instance': instance,
        'form': form,
    }
    template = 'posts/post_update.html'
    return render(request, template, context)


@login_required
def posts_delete(request, id=None):
    """Deleting individual item"""
    if not request.user.is_staff or not request.user.is_superuser:
        raise Http404
    instance = get_object_or_404(Post, id=id)
    instance.delete()
    messages.success(request, 'Deleted Successfully !', extra_tags='html_safe')
    return redirect('home')



def post_pending(request, id=None):
    post = Post.objects.get(id=id)
    post.completed = False
    post.save()
    return redirect('/')

def post_completed(request, id=None):
    post = Post.objects.get(id=id)
    post.completed = True
    post.completed_date = timezone.now()
    post.save()
    return redirect('/')


