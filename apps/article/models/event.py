from django.db import models
from django.urls import reverse

from django.utils.text import slugify


class Event(models.Model):
    title = models.CharField(max_length=225)
    slug = models.SlugField(unique=True, max_length=225)
    description = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to='events/', null=True, blank=True)

    def get_absolute_url(self):
        return reverse('event_detail', kwargs={'event_slug': self.slug})

    def __str__(self):
        return self.title
