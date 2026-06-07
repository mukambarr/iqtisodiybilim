from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.sessions.models import Session

from django.urls import reverse_lazy
from django.shortcuts import redirect
from django.views.generic.edit import FormView

from ..forms.change_password import (
    ChangePasswordForm,
)

from ..utils.rate_limit import SimpleRateLimit


class ChangePasswordView(LoginRequiredMixin, FormView):
    template_name = "pages/change_password.html"
    form_class = ChangePasswordForm
    success_url = reverse_lazy("user:my-profile")
    login_url = reverse_lazy("user:login")

    rate_limiter = SimpleRateLimit(limit=3, window=60)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

    def dispatch(self, request, *args, **kwargs):
        ip = request.META.get("REMOTE_ADDR")
        key = f"change_email_{ip}"

        if self.rate_limiter.is_limited(request, key):
            messages.error(
                request,
                "Juda ko'p urinish. 1 daqiqa kuting."
            )
            return redirect("user:change-password")

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        user = self.request.user
        user.set_password(form.cleaned_data["new_password"])
        user.save()

        update_session_auth_hash(self.request, user)

        for session in Session.objects.iterator():
            data = session.get_decoded()

            if data.get("_auth_user_id") == str(user.id):
                if session.session_key != self.request.session.session_key:
                    session.delete()

        messages.success(
            self.request, "Parolingiz muvaffaqiyatli o'zgartirildi")
        return super().form_valid(form)
