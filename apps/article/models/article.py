from django.db import models
from django.db.models import Avg
from django.urls import reverse
<<<<<<< HEAD
from django.utils.text import slugify
=======
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c


class Article(models.Model):
    title = models.CharField(max_length=200, unique=True, db_index=True)
<<<<<<< HEAD
    slug = models.SlugField(max_length=200, db_index=True, unique=True)
=======
    slug = models.SlugField(max_length=200, db_index=True)
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
    image = models.ImageField(upload_to='articles/')
    description = models.TextField()
    author = models.ForeignKey(
        to='user.CustomUser',
<<<<<<< HEAD
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
=======
        on_delete=models.CASCADE,
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
        related_name='article_author',
        db_index=True,
        limit_choices_to={
            'is_staff': True,
<<<<<<< HEAD
        },
    )
    category = models.ForeignKey('category.Category', on_delete=models.PROTECT, related_name='article_category', db_index=True)
=======
            'is_superuser': True,
        },
    )
    category = models.ForeignKey('category.Category', on_delete=models.CASCADE, related_name='article_category', db_index=True)
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
    tags = models.ManyToManyField('category.Tag', blank=True, related_name='article_tags', db_index=True)
    views = models.PositiveIntegerField(default=0, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Maqola'
        verbose_name_plural = 'Maqolalar'

    def __str__(self):
        return self.title

<<<<<<< HEAD
    def save(self, *args, **kwargs):
        base = (self.slug or slugify(self.title) or "maqola")[:200]
        candidate = base
        suffix = 2
        while type(self).objects.filter(slug=candidate).exclude(pk=self.pk).exists():
            tail = f"-{suffix}"
            candidate = f"{base[:200 - len(tail)]}{tail}"
            suffix += 1
        self.slug = candidate
        super().save(*args, **kwargs)

=======
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
    def get_absolute_url(self, *args, **kwargs):
        return reverse('article_detail', kwargs={'article_slug': self.slug})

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
