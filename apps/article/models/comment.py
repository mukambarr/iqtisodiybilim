from django.db import models

from ..models.article import Article


RATE_CHOICES = [
    (5, "⭐ 5 — A'lo"),
    (4, "⭐ 4 — Yaxshi"),
    (3, "⭐ 3 — O'rtacha"),
    (2, "⭐ 2 — Yomon"),
    (1, "⭐ 1 — Juda yomon"),
]


class Comment(models.Model):
    article = models.ForeignKey(
        Article, on_delete=models.CASCADE, related_name='comment_article')
    user = models.ForeignKey(
        'user.CustomUser',
        on_delete=models.SET_NULL,
        null=True,
        related_name='comment_user')
    rate = models.IntegerField(choices=RATE_CHOICES)
    comment = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        user_email = self.user.email if self.user else "Deleted User"
        return f"{user_email} --> {self.article.title}"

    class Meta:
        verbose_name = 'Comment'
        verbose_name_plural = 'Comments'
