from django.db import models


class Contact(models.Model):
    full_name = models.CharField(max_length=100, db_index=True)
    email = models.EmailField(max_length=100, db_index=True)
    telegram_username = models.CharField(max_length=100, null=True, blank=True, db_index=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Aloqa (Adminga xabar)'
        verbose_name_plural = 'Aloqalar (Adminga xabarlar)'

    def __str__(self):
        return self.full_name
