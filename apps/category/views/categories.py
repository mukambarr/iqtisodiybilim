from django.shortcuts import get_object_or_404, render
from django.views import View

from apps.article.models.article import Article
from ..models.categories import Category


class CategoryPageView(View):
    def get(self, request, category_slug):
        category = get_object_or_404(Category, slug=category_slug)

        base_articles = (
            Article.objects
            .select_related('category', 'author')
            .prefetch_related('tags')
        )

        articles = base_articles.filter(category=category)
        latest_articles = base_articles.order_by('-created_at')[:3]
        popular_articles = base_articles.order_by('-views')[:3]

        context = {
            'category': category,
            'articles': articles,
            'latest_articles': latest_articles,
            'popular_articles': popular_articles
        }

        return render(request, 'pages/categories.html', context)
