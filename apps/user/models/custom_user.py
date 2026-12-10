from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission
from ..managers.custom_user import CustomUserManager
from django.utils import timezone


class CustomUser(AbstractUser):
    username = None
    first_name = None
    last_name = None

    email = models.EmailField(unique=True, db_index=True)

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)

    last_login = models.DateTimeField(null=True, blank=True)
    date_joined = models.DateTimeField(default=timezone.now)

    password = models.CharField(max_length=128)

    groups = models.ManyToManyField("user.CustomGroup", blank=True, related_name="user_set", related_query_name="user", db_index=True)
    user_permissions = models.ManyToManyField(Permission, blank=True, related_name="user_set", related_query_name="user", db_index=True)

    objects = CustomUserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = 'Foydalanuvchi'
        verbose_name_plural = 'Foydalanuvchilar'

    def __str__(self):
        return self.email


class CustomGroup(Group):
    class Meta:
        proxy = True
        verbose_name = "Guruh"
        verbose_name_plural = "Guruhlar"
