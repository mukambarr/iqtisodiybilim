from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import TemplateView

from ..models.article import Article
from ..models.comment import Comment


class HomeView(View):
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
            'popular': popular_articles,
        }

        return render(request, 'index.html', context)


class AboutView(TemplateView):
    template_name = "about.html"


class DeleteCommentView(View):
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.info(
                request, "Bu amal uchun tizimga kirishingiz kerak 😊")
            return redirect(reverse_lazy('user:login'))
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, comment_id):
        comment = get_object_or_404(
            Comment.objects.select_related('article'), id=comment_id)

        if comment.user_id != request.user.id:
            messages.error(
                request, "Siz faqat o'zingiz yozgan fikrlarni o'chira olasiz")
            return redirect(comment.article.get_absolute_url())

        comment.delete()
        messages.success(request, "Fikringiz o'chirildi")
        return redirect(comment.article.get_absolute_url())
