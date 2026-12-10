from django.shortcuts import get_object_or_404, render
<<<<<<< HEAD
from django.core.paginator import Paginator
=======
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
from django.views import View
from apps.article.models.article import Article
from ..models.categories import Category


class CategoryView(View):
    def get(self, request, category_slug):
        category = get_object_or_404(Category, slug=category_slug)

        category_articles = (
            Article.objects
            .filter(category=category)
            .select_related('author', "author__profile")
            .prefetch_related('tags')
        )

<<<<<<< HEAD
        page_obj = Paginator(category_articles.order_by('-created_at'), 9).get_page(request.GET.get('page'))
        context = {
            'category': category,
            'articles': page_obj.object_list,
            'page_obj': page_obj,
            'is_paginated': page_obj.has_other_pages(),
=======
        context = {
            'category': category,
            'articles': category_articles.order_by('-created_at'),
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
            'latest_articles': category_articles.order_by('-created_at')[:3],
            'popular_articles': category_articles.order_by('-views')[:3],
        }

        return render(request, 'categories.html', context)
