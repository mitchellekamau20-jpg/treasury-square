from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render

from .models import Post


@login_required
def post_list(request):
    posts = Post.objects.filter(is_published=True).select_related("category")
    return render(request, "blog/list.html", {"posts": posts})


@login_required
def post_detail(request, slug):
    post = get_object_or_404(
        Post.objects.select_related("category"), slug=slug, is_published=True
    )
    return render(request, "blog/detail.html", {"post": post})
