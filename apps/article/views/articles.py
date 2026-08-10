from django.contrib import messages
from django.db.models import F
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import ListView
from ..forms.comment import CommentForm
from ..models.article import Article
from ..models.comment import Comment
from ..models.saved_basket import SavedBasketItem


class ArticleDetailView(View):
    template_name = 'article_detail.html'

    def _get_article(self, article_slug):
        return get_object_or_404(
            Article.objects
            .select_related('author', 'category', "author__profile")
            .prefetch_related('tags'),
            slug=article_slug,
        )

    def _get_related_articles(self, article):
        return Article.objects.filter(
            category=article.category,
        ).exclude(id=article.id).prefetch_related('tags').select_related('author', "author__profile")[:5]

    def _get_reading_time_by_description_len(self, article):
        words = len(article.description.split())
        return max(1, round(words / 200))

    def _get_is_saved(self, request, article):
        if not request.user.is_authenticated:
            return False
        return SavedBasketItem.objects.filter(
            saved_basket__user=request.user,
            article=article,
        ).exists()

    def _get_comments(self, article):
        return Comment.objects.filter(
            article=article,
        ).select_related('user', "user__profile").order_by('-created_at')

    def _get_context(self, request, article, form=None):
        return {
            "article": article,
            "related_articles": self._get_related_articles(article),
            "comments": self._get_comments(article),
            "form": form or CommentForm(),
            "is_saved": self._get_is_saved(request, article),
            "reading_time": self._get_reading_time_by_description_len(article),
        }

    def get(self, request, article_slug):
        article = self._get_article(article_slug)

        Article.objects.filter(id=article.id).update(
            views=F('views') + 1
        )

        article.views += 1

        return render(
            request,
            self.template_name,
            self._get_context(request, article),
        )

    def post(self, request, article_slug):
        if not request.user.is_authenticated:
            messages.info(
                request, "Izoh qoldirish uchun profilingizga kiring")
            return redirect(reverse_lazy('login'))

        article = self._get_article(article_slug)
        form = CommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.article = article
            comment.save()

            messages.success(
                request, "Izohingiz uchun rahmat")
            return redirect(article.get_absolute_url())

        return render(
            request,
            self.template_name,
            self._get_context(request, article, form),
        )


class ArticleListView(ListView):
    model = Article
    template_name = "articles.html"
    context_object_name = "articles"
    ordering = ["-created_at"]

    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .select_related("category", "author", "author__profile")
            .prefetch_related("tags")
        )
