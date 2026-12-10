from django.db import models


class Profile(models.Model):
    user = models.OneToOneField("user.CustomUser", on_delete=models.CASCADE, related_name='profile', db_index=True)
    first_name = models.CharField(max_length=100, null=True, blank=True, db_index=True)
    last_name = models.CharField(max_length=100, null=True, blank=True, db_index=True)
    profile_image = models.ImageField(upload_to='profile_images', null=True, blank=True)
    bio = models.TextField(null=True, blank=True)

    class Meta:
        verbose_name = 'Foydalanuvchi profili'
        verbose_name_plural = 'Foydalanuvchilar profili'

    @property
    def full_name(self):
        if self.first_name and self.last_name:
            return f"{self.first_name} {self.last_name}"
        return f"Foydalanuvchi"

    def __str__(self):
        return f"Profile of {self.user.email}"
