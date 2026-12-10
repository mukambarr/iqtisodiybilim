from django.views.generic import ListView
<<<<<<< HEAD
from django.db.models import Q
=======
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c

from ..models.article import Article


class ArticleListView(ListView):
    model = Article
    template_name = "articles.html"
    context_object_name = "articles"
    ordering = ["-created_at"]
    paginate_by = 3

    def get_queryset(self):
<<<<<<< HEAD
        queryset = (
=======
        return (
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
            super()
            .get_queryset()
            .select_related(
                "category",
                "author",
                "author__profile",
            )
            .prefetch_related("tags")
        )
<<<<<<< HEAD
        search = self.request.GET.get("q", "").strip()
        tag_id = self.request.GET.get("tag", "").strip()
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search)
                | Q(description__icontains=search)
                | Q(tags__title__icontains=search)
            ).distinct()
        if tag_id.isdigit():
            queryset = queryset.filter(tags__id=int(tag_id))
        return queryset
=======
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
