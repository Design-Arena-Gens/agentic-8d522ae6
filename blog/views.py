from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from .models import Post, Comment
from django.core.paginator import Paginator


def post_list(request):
    posts = Post.objects.filter(status='published', published_date__lte=timezone.now())
    paginator = Paginator(posts, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'blog/post_list.html', {'page_obj': page_obj})


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, status='published')
    comments = post.comments.filter(approved=True)

    if request.method == 'POST':
        author = request.POST.get('author')
        email = request.POST.get('email')
        content = request.POST.get('content')

        if author and email and content:
            Comment.objects.create(
                post=post,
                author=author,
                email=email,
                content=content
            )
            return redirect('post_detail', slug=slug)

    return render(request, 'blog/post_detail.html', {'post': post, 'comments': comments})
