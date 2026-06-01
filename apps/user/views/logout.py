from django.contrib import messages
from django.contrib.auth.views import LogoutView
from django.urls import reverse_lazy


class CustomLogoutView(LogoutView):
    next_page = reverse_lazy("article:home")

    def dispatch(self, request, *args, **kwargs):
        messages.success(request, "Siz tizimdan muvaffaqiyatli chiqdingiz")
        return super().dispatch(request, *args, **kwargs)
