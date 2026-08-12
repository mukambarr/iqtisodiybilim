from django.db.models import F
from django.shortcuts import render
from django.views import View

from ..models.article import Article
from ..utils.article import get_article
from ..utils.article_detail import get_article_detail_context


class ArticleDetailView(View):
    template_name = "article_detail.html"

    def get(self, request, article_slug):
        article = get_article(article_slug)

        Article.objects.filter(id=article.id).update(
            views=F("views") + 1
        )

        article.views += 1

        context = get_article_detail_context(request, article)

        return render(
            request,
            self.template_name,
            context,
        )
