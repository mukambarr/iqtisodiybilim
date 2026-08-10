from django.db import models


class SavedBasket(models.Model):
    user = models.OneToOneField('user.CustomUser', on_delete=models.CASCADE, related_name='saved_basket', db_index=True)

    def __str__(self):
        return f"{self.user.email} - Saved Basket"

    class Meta:
        verbose_name = 'Saqlangan maqola qutisi'
        verbose_name_plural = 'Saqlangan maqolalar qutisi'


class SavedBasketItem(models.Model):
    saved_basket = models.ForeignKey("article.SavedBasket", on_delete=models.CASCADE, related_name='items', db_index=True)
    article = models.ForeignKey("article.Article", on_delete=models.CASCADE, related_name='saved_basket_items', db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.saved_basket.user.email} - {self.article.title}"

    class Meta:
        verbose_name = 'Saqlangan maqola'
        verbose_name_plural = 'Saqlangan maqolalar'
        constraints = [
            models.UniqueConstraint(
                fields=['saved_basket', 'article'], name='unique_saved_basket_item')
        ]
