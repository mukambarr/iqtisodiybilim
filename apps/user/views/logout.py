from django.contrib import messages
from django.contrib.auth.views import LogoutView


class CustomLogoutView(LogoutView):
    def dispatch(self, request, *args, **kwargs):
        messages.success(request, "Profilingizdan chiqdingiz")
        return super().dispatch(request, *args, **kwargs)
