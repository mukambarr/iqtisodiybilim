from django.db import models
from django.urls import reverse
<<<<<<< HEAD
from django.utils.text import slugify
=======
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c


class Event(models.Model):
    title = models.CharField(max_length=200, unique=True, db_index=True)
<<<<<<< HEAD
    slug = models.SlugField(max_length=200, db_index=True, unique=True)
    description = models.TextField()
    image = models.ImageField(upload_to='events/')
    event_date = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        base = (self.slug or slugify(self.title) or "tadbir")[:200]
        candidate = base
        suffix = 2
        while type(self).objects.filter(slug=candidate).exclude(pk=self.pk).exists():
            tail = f"-{suffix}"
            candidate = f"{base[:200 - len(tail)]}{tail}"
            suffix += 1
        self.slug = candidate
        super().save(*args, **kwargs)

=======
    slug = models.SlugField(max_length=200, db_index=True)
    description = models.TextField()
    image = models.ImageField(upload_to='events/')
    created_at = models.DateTimeField(auto_now_add=True)

>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
    def get_absolute_url(self):
        return reverse('event_detail', kwargs={'event_slug': self.slug})

    class Meta:
        verbose_name = 'Tadbir'
        verbose_name_plural = 'Tadbirlar'

    def __str__(self):
        return self.title
