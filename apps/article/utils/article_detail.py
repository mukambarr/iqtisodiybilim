from ..forms.comment import CommentForm

from .article import (
    get_related_articles,
    get_reading_time,
    get_is_saved,
)
from .comment import get_article_comments


def get_article_detail_context(request, article, form=None):
    return {
        "article": article,
        "related_articles": get_related_articles(article),
        "comments": get_article_comments(article),
        "form": form or CommentForm(),
        "is_saved": get_is_saved(request, article),
        "reading_time": get_reading_time(article),
    }
