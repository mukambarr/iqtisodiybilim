from django.db import models

RATE_CHOICES = [
    (5, "⭐ 5 - A'lo"),
    (4, "⭐ 4 - Yaxshi"),
    (3, "⭐ 3 - O'rtacha"),
    (2, "⭐ 2 - Yomon"),
    (1, "⭐ 1 - Juda yomon"),
]

class Comment(models.Model):
    article = models.ForeignKey("article.Article", on_delete=models.CASCADE, related_name='comment_article', db_index=True)
    user = models.ForeignKey('user.CustomUser', on_delete=models.SET_NULL, null=True, related_name='comment_user', db_index=True)
    rate = models.IntegerField(choices=RATE_CHOICES, db_index=True)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Izoh'
        verbose_name_plural = 'Izohlar'

    def __str__(self):
        user_email = self.user.email if self.user else "Deleted User"
        return f"{user_email} --> {self.article.title}"
