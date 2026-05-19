from django.db import models
from django.db.models import Avg

from django.urls import reverse

from django.utils.text import slugify


class Article(models.Model):
    title = models.CharField(max_length=250, unique=True)
    slug = models.SlugField(max_length=300, unique=True, null=True, blank=True)
    image = models.ImageField(upload_to='articles/', null=True, blank=True)
    image_2 = models.ImageField(upload_to='articles/', null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    description_2 = models.TextField(null=True, blank=True)
    author = models.ForeignKey(
        'user.CustomUser', on_delete=models.CASCADE, related_name='article_author')
    category = models.ForeignKey(
        'category.Category', on_delete=models.CASCADE, related_name='article_category')
    tags = models.ManyToManyField(
        'category.Tag', blank=True, related_name='article_tags')
    views = models.PositiveIntegerField(default=0)
    published_at = models.DateTimeField(null=True, blank=True)
    reading_time = models.PositiveSmallIntegerField(null=True, blank=True)
    last_viewed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = 'Article'
        verbose_name_plural = 'Articles'

    def get_absolute_url(self, *args, **kwargs):
        return reverse('article:article-detail', kwargs={'slug': self.slug})

    @property
    def average_rate(self):
        avg = self.comment_article.aggregate(avg=Avg("rate"))["avg"]
        return round(avg, 1) if avg else 0

    @property
    def rate_count(self):
        return self.comment_article.count()

    @property
    def comment_count(self):
        return self.comment_article.count()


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
        'user.CustomUser', on_delete=models.SET_NULL, null=True, related_name='comment_user')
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
