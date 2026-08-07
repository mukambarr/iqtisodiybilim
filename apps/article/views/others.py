from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect
from django.views import View
from django.views.generic import TemplateView
from ..models.article import Article
from ..models.comment import Comment
from ..models.event import Event


class HomeView(TemplateView):
    template_name = "home.html"

    def get_queryset(self):
        return (
            Article.objects
            .select_related("category", "author", "author__profile")
            .prefetch_related("tags")
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        queryset = self.get_queryset()

        context["latest"] = queryset.order_by("-created_at")[:3]
        context["popular"] = queryset.order_by("-views")[:3]
        context["latest_events"] = Event.objects.order_by("-created_at")[:3]

        return context


class AboutView(TemplateView):
    template_name = "about.html"


class DeleteCommentView(View):
    def post(self, request, comment_id):
        comment = get_object_or_404(
            Comment.objects.select_related('article'), id=comment_id)
        comment.delete()
        messages.success(request, "Izohingiz o'chirildi")
        return redirect(comment.article.get_absolute_url())
