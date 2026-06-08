from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views import View
from django.views.generic import ListView

from apps.user.models.agents import Agent
from ..models.article import Article
from ..models.comment import Comment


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
            messages.error(
                request, "Siz faqat o'zingiz yozgan fikrlarni o'chira olasiz")
            return redirect(comment.article.get_absolute_url())

        comment.delete()
        messages.success(request, "Fikringiz o'chirildi")
        return redirect(comment.article.get_absolute_url())
