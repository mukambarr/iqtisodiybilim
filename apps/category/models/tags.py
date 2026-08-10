from django.db import models


class Tag(models.Model):
    title = models.CharField(max_length=100, unique=True, db_index=True)

    class Meta:
        verbose_name = 'Teg'
        verbose_name_plural = 'Teglar'

    def __str__(self):
        return self.title
