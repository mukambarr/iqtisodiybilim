from ..models.comment import Comment


def get_article_comments(article):
    return (
        Comment.objects
        .filter(article=article)
        .select_related(
            "user",
            "user__profile",
        )
        .order_by("-created_at")
    )
