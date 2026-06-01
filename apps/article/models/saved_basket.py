from django.db import models

from ..models.article import Article


class SavedBasket(models.Model):
    user = models.ForeignKey(
        'user.CustomUser', on_delete=models.CASCADE, related_name='saved_baskets')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - Saved Basket"

    class Meta:
        verbose_name = 'Saved Basket'
        verbose_name_plural = 'Saved Baskets'
        constraints = [
            models.UniqueConstraint(
                fields=['user'], name='unique_saved_basket_user')
        ]


class SavedBasketItem(models.Model):
    saved_basket = models.ForeignKey(
        SavedBasket, on_delete=models.CASCADE, related_name='items')
    article = models.ForeignKey(
        Article, on_delete=models.CASCADE, related_name='saved_basket_items')
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.saved_basket.user.email} - {self.article.title}"

    class Meta:
        verbose_name = 'Saved Basket Item'
        verbose_name_plural = 'Saved Basket Items'
        constraints = [
            models.UniqueConstraint(
                fields=['saved_basket', 'article'], name='unique_saved_basket_item')
        ]
