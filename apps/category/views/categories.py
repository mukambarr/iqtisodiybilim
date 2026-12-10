from django.shortcuts import get_object_or_404, render
from django.core.paginator import Paginator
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

        page_obj = Paginator(category_articles.order_by('-created_at'), 9).get_page(request.GET.get('page'))
        context = {
            'category': category,
            'articles': page_obj.object_list,
            'page_obj': page_obj,
            'is_paginated': page_obj.has_other_pages(),
            'latest_articles': category_articles.order_by('-created_at')[:3],
            'popular_articles': category_articles.order_by('-views')[:3],
        }

        return render(request, 'categories.html', context)
