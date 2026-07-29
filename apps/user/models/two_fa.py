from datetime import timedelta

from django.db import models

from django.utils import timezone

from django.conf import settings


def get_expires_at():
    return timezone.now() + timedelta(minutes=5)


class TwoFACode(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='two_fa')
    code = models.CharField(max_length=64)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(default=get_expires_at)
    is_used = models.BooleanField(default=False)
    attempts = models.PositiveIntegerField(default=0)

    def is_expired(self):
        return timezone.now() > self.expires_at

    class Meta:
        verbose_name = "Two FA Code"
        verbose_name = "Two FA Codes"

    def __str__(self):
        return f"{self.user.profile.full_name} - {self.created_at}"
