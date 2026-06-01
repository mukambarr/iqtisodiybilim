from django.contrib import messages
from django.db.models import F
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.urls import reverse_lazy
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView

from apps.user.models import Agent

from .forms import CommentForm
from .models import Article, Comment, SavedBasket, SavedBasketItem


class ArticleDetailPage(View):

    def get(self, request, slug):
        article = get_object_or_404(
            Article.objects.select_related('author', 'category')
            .prefetch_related('tags'),
            slug__exact=slug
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

    def post(self, request, slug):
        url = reverse_lazy('user:login')

        if not request.user.is_authenticated:
            messages.info(
                request, "Fikr qoldirish uchun tizimga kirishingiz kerak")
            return redirect(url)

        article = get_object_or_404(Article, slug__exact=slug)

        form = CommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.article = article
            comment.save()

            messages.success(
                request, "Fikringiz muvaffaqiyatli joylashtirildi")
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


class HomePage(View):
    def get(self, request):
        base_articles = (
            Article.objects
            .select_related('category', 'author')
            .prefetch_related('tags')
        )

        latest_articles = base_articles.order_by('-created_at')[:3]

        popular_articles = base_articles.order_by('-views')[:3]

        context = {
            'latest': latest_articles,
            'popular': popular_articles
        }

        return render(request, 'main/index.html', context)


class AboutPageView(ListView):
    model = Agent
    template_name = "pages/about.html"
    context_object_name = "agents"

    def get_queryset(self):
        return Agent.objects.all()[:3]


class DeleteComment(View):
    def post(self, request, comment_id):
        comment = get_object_or_404(
            Comment.objects.select_related('user', 'article'), id=comment_id)

        if request.user != comment.user:
            messages.error(request, "Bu fikrni o'chirishga ruxsat yo'q")
            return redirect(comment.article.get_absolute_url())

        comment.delete()
        messages.success(request, "Fikr muvaffaqiyatli o'chirildi")
        return redirect(comment.article.get_absolute_url())


class ToggleSaveArticleView(LoginRequiredMixin, View):
    login_url = reverse_lazy('user:login')

    def post(self, request, article_id):
        article = get_object_or_404(Article.objects.select_related(
            'author', 'category').prefetch_related("tags"), id=article_id)

        basket, created = SavedBasket.objects.get_or_create(user=request.user)

        saved_item = SavedBasketItem.objects.filter(
            saved_basket=basket, article=article)

        if saved_item.exists():
            saved_item.delete()
            messages.success(request, "Maqola saqlanganlardan olib tashlandi.")
        else:
            SavedBasketItem.objects.create(
                saved_basket=basket, article=article)
            messages.success(request, "Maqola muvaffaqiyatli saqlandi.")

        return redirect(request.META.get('HTTP_REFERER', '/'))


class SavedArticlesView(LoginRequiredMixin, View):
    login_url = reverse_lazy('user:login')

    def get(self, request):
        basket = get_object_or_404(
            SavedBasket.objects.select_related('user'), user=request.user)

        items = SavedBasketItem.objects.filter(
            saved_basket=basket).select_related("saved_basket", "article")
        items_count = items.count()

        if not items.exists():
            context = {
                "items": [],
                "items_count": 0,
            }
            messages.info(request, "Siz saqlangan maqolalarga ega emassiz.")
            return render(request, 'pages/saved_articles.html', context)

        context = {
            "items": items,
            "items_count": items_count,
        }

        return render(request, 'pages/saved_articles.html', context)
