from ..models.article import Article
from ..models.saved_basket import SavedBasketItem
from django.shortcuts import get_object_or_404


def get_article(article_slug):
    return get_object_or_404(
        Article.objects
        .select_related(
            "author",
            "category",
            "author__profile",
        )
        .prefetch_related("tags"),
        slug=article_slug,
    )


def get_related_articles(article):
    return (
        Article.objects
        .filter(category=article.category)
        .exclude(id=article.id)
        .select_related(
            "author",
            "author__profile",
        )[:5]
    )


def get_reading_time(article):
    words = len(article.description.split()) if article.description else 0
    return max(1, round(words / 200))


def get_is_saved(request, article):
    if not request.user.is_authenticated:
        return False

    return SavedBasketItem.objects.filter(
        saved_basket__user=request.user,
        article=article,
    ).exists()
