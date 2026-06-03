from django.contrib.auth.views import PasswordResetView
from django.urls import reverse_lazy

from .forms import CustomPasswordResetForm


class CustomPasswordResetView(PasswordResetView):
    form_class = CustomPasswordResetForm

    template_name = "registration/password_reset_form.html"
    success_url = reverse_lazy("password_reset_done")
