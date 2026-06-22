from django.shortcuts import render, get_object_or_404, redirect
from app.models import Post, Category


def home(request):
    posts = Post.objects.filter(is_published=True)
    return render(request, 'home.html', {
        'posts': posts
    })


def normallist(request):
    posts = Post.objects.filter(is_published=True).select_related('category', 'author')
    return render(request, 'normallist.html', {
        'posts': posts
    })


def normalpost(request):

    if request.method == 'POST':

        category_name = request.POST.get('category')

        category, created = Category.objects.get_or_create(
            name=category_name
        )

        post = Post.objects.create(
            author=request.user,
            category=category,

            title=request.POST.get('title'),
            description=request.POST.get('excerpt'),
            content=request.POST.get('content'),

            author_name=request.POST.get('author_name'),
            role=request.POST.get('role'),
            email=request.POST.get('email'),

            tags=request.POST.get('tags'),

            image=request.FILES.get('cover_image'),

            price=request.POST.get('price'),
            duration=request.POST.get('duration'),
            website=request.POST.get('website'),

            level=request.POST.get('level'),
            language=request.POST.get('language'),

            institute=request.POST.get('institute'),
            certificate=request.POST.get('certificate'),

            author_bio=request.POST.get('author_bio'),
            meta_desc=request.POST.get('meta_desc'),

            is_published=True
        )

        # Send the user straight to their new post instead of the home feed,
        # so they immediately see the rich content rendered correctly.
        return redirect('post_detail', post_id=post.id)

    return render(request, 'normalpost.html')


def post_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    # tags is a plain comma-separated CharField, so split it here —
    # Django templates can't split strings on commas on their own.
    tag_list = []
    if post.tags:
        tag_list = [t.strip() for t in post.tags.split(',') if t.strip()]

    return render(request, 'post_detail.html', {
        'post': post,
        'tag_list': tag_list,
    })
