from django.views.generic import TemplateView
from ..models.article import Article
<<<<<<< HEAD
from ..models.event import Event
from apps.category.models import Category, Tag
=======
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
from ..utils.latest_events import get_latest_events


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
        context["latest_events"] = get_latest_events()

        return context


class AboutView(TemplateView):
    template_name = "about.html"
<<<<<<< HEAD

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["article_count"] = Article.objects.count()
        context["category_count"] = Category.objects.count()
        context["tag_count"] = Tag.objects.count()
        context["event_count"] = Event.objects.count()
        return context
=======
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
