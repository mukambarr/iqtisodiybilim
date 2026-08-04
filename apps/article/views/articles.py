from django.contrib import messages
from django.db.models import F
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.urls import reverse_lazy
from django.views import View

from ..forms.comment import CommentForm
from ..models.article import Article
from ..models.comment import Comment
from ..models.saved_basket import SavedBasketItem


class ArticleDetailView(View):
    template_name = 'article_detail.html'

    def _get_is_saved(self, request, article):
        if not request.user.is_authenticated:
            return False
        return SavedBasketItem.objects.filter(
            saved_basket__user=request.user,
            article=article,
        ).exists()

    def _get_comments(self, article):
        return Comment.objects.filter(
            article=article
        ).select_related('user').order_by('-created_at')

    def get(self, request, article_slug):
        article = get_object_or_404(
            Article.objects.select_related('author', 'category')
            .prefetch_related('tags'),
            slug=article_slug
        )

        related_articles = Article.objects.filter(
            category=article.category
        ).exclude(id=article.id).select_related('author')[:5]

        Article.objects.filter(id=article.id).update(
            views=F('views') + 1,
            last_viewed_at=timezone.now()
        )
        article.views += 1

        return render(request, self.template_name, {
            'article': article,
            'related_articles': related_articles,
            'comments': self._get_comments(article),
            'form': CommentForm(),
            'is_saved': self._get_is_saved(request, article),
        })

    def post(self, request, article_slug):
        if not request.user.is_authenticated:
            messages.info(
                request, "Fikr qoldirish uchun tizimga kirishingiz kerak 😊")
            return redirect(reverse_lazy('user:login'))

        article = get_object_or_404(
            Article.objects.select_related('author', 'category')
            .prefetch_related('tags'),
            slug=article_slug
        )

        form = CommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.article = article
            comment.save()

            messages.success(
                request, "Fikringiz uchun rahmat! U muvaffaqiyatli joylashtirildi")
            return redirect(article.get_absolute_url())

        related_articles = Article.objects.filter(
            category=article.category
        ).exclude(id=article.id).select_related('author')[:5]

        return render(request, self.template_name, {
            'article': article,
            'related_articles': related_articles,
            'comments': self._get_comments(article),
            'form': form,
            'is_saved': self._get_is_saved(request, article),
        })


class ArticleListView(View):
    def get(self, request):
        articles = (
            Article.objects
            .select_related('category', 'author')
            .prefetch_related('tags')
            .order_by('-created_at')
        )

        return render(request, 'articles.html', context={'articles': articles})
