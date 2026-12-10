from django.apps import AppConfig


class UserConfig(AppConfig):
    name = 'apps.user'
    verbose_name = "Foydalanuvchilar"

    def ready(self):
        import apps.user.signals
