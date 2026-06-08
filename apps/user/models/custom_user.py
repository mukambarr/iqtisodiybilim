from django.db import models

from django.contrib.auth.models import AbstractUser

from ..managers.custom_user import CustomUserManager


class CustomUser(AbstractUser):
    username = None

    first_name = None
    last_name = None

    # groups = None
    # user_permissions = None

    email = models.EmailField(unique=True)

    is_2fa_enabled = models.BooleanField(default=False)

    objects = CustomUserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = "User"
        verbose_name_plural = "Users"

    def __str__(self):
        if self.first_name and self.last_name:
            return f"{self.first_name} {self.last_name}"
        return f"{self.email}"
