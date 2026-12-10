from django.db import models
<<<<<<< HEAD
from django.utils.text import slugify
=======
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c


class Category(models.Model):
    title = models.CharField(max_length=100, unique=True, db_index=True)
<<<<<<< HEAD
    slug = models.SlugField(max_length=100, db_index=True, unique=True)

    def save(self, *args, **kwargs):
        base = (self.slug or slugify(self.title) or "kategoriya")[:100]
        candidate = base
        suffix = 2
        while type(self).objects.filter(slug=candidate).exclude(pk=self.pk).exists():
            tail = f"-{suffix}"
            candidate = f"{base[:100 - len(tail)]}{tail}"
            suffix += 1
        self.slug = candidate
        super().save(*args, **kwargs)
=======
    slug = models.SlugField(max_length=100, db_index=True)
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c

    class Meta:
        verbose_name = 'Kategoriya'
        verbose_name_plural = 'Kategoriyalar'

    def __str__(self):
        return self.title
