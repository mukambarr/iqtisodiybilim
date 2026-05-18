from django.contrib import messages
from django.db.models import F
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import ListView

from user.models import Agent

from .forms import CommentForm
from .models import Article, Comment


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

        return render(request, 'article-detail.html', {
            'article': article,
            'related_articles': related_articles,
            'comments': comments,
            'form': form,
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

        return render(request, 'article-detail.html', {
            'article': article,
            'comments': comments,
            'form': form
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

        return render(request, 'articles.html', context={'articles': articles})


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

        return render(request, 'index.html', context)


class AboutPageView(ListView):
    model = Agent
    template_name = "about.html"
    context_object_name = "agents"

    def get_queryset(self):
        return Agent.objects.all()[:3]
