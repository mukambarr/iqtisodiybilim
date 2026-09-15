from django.views.generic import ListView

from ..models.article import Article


class ArticleListView(ListView):
    model = Article
    template_name = "articles.html"
    context_object_name = "articles"
    ordering = ["-created_at"]
    paginate_by = 3

    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .select_related(
                "category",
                "author",
                "author__profile",
            )
            .prefetch_related("tags")
        )
