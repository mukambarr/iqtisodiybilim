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


class ArticleDetailPage(View):

    def get(self, request, article_slug):
        article = get_object_or_404(
            Article.objects.select_related('author', 'category')
            .prefetch_related('tags'),
            slug__exact=article_slug
        )

        related_articles = Article.objects.filter(
            category=article.category
        ).exclude(id=article.id)[:5]

        comments = Comment.objects.filter(
            article=article
        ).select_related('user').order_by('-created_at')

        form = CommentForm()

        Article.objects.filter(id=article.id).update(
            views=F('views') + 1,
            last_viewed_at=timezone.now()
        )

        is_saved = False

        if request.user.is_authenticated:
            is_saved = SavedBasketItem.objects.filter(
                saved_basket__user=request.user,
                article=article,
            ).exists()

        return render(request, 'pages/article-detail.html', {
            'article': article,
            'related_articles': related_articles,
            'comments': comments,
            'form': form,
            'is_saved': is_saved,
        })

    def post(self, request, article_slug):
        url = reverse_lazy('user:login')

        if not request.user.is_authenticated:
            messages.info(
                request, "Fikr qoldirish uchun tizimga kirishingiz kerak 😊")
            return redirect(url)

        article = get_object_or_404(Article, slug__exact=article_slug)

        form = CommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.article = article
            comment.save()

            messages.success(
                request, "Fikringiz uchun rahmat! U muvaffaqiyatli joylashtirildi")
            return redirect(article.get_absolute_url())

        comments = Comment.objects.filter(
            article=article).order_by('-created_at')

        is_saved = False

        is_saved = SavedBasketItem.objects.filter(
            saved_basket__user=request.user,
            article=article,
        ).exists()

        return render(request, 'pages/article-detail.html', {
            'article': article,
            'comments': comments,
            'form': form,
            "is_saved": is_saved,
        })


class ArticleListPage(View):
    def get(self, request):
        query = request.GET.get('q', '').strip()
        tag = request.GET.get('tag', '').strip()

        articles = (
            Article.objects
            .select_related('category', 'author')
            .prefetch_related('tags')
            .order_by('-created_at')
        )

        if query:
            articles = articles.filter(title__icontains=query)

        if tag:
            articles = articles.filter(tags__slug__exact=tag)

        return render(request, 'pages/articles.html', context={'articles': articles})
