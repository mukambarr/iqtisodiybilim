from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.sessions.models import Session

from django.urls import reverse_lazy
from django.shortcuts import redirect
from django.views.generic.edit import FormView
from django.utils.timezone import now

from ..forms.change_password import (
    ChangePasswordForm,
)

from ..utils.rate_limit import SimpleRateLimit
from apps.common.utils.async_send_email import async_send_email
from apps.common.utils.network import get_client_ip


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
        ip = get_client_ip(request)
        key = f"change_email_{ip}"

        if self.rate_limiter.is_limited(request, key):
            messages.error(
                request,
                "Siz juda tez-tez urinmoqdasiz. Iltimos, 1 daqiqa kutib, yana urinib ko'ring")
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

        ip = get_client_ip(self.request)
        user_agent = self.request.META.get("HTTP_USER_AGENT")

        async_send_email(
            subject="Akkauntingiz paroli muvaffaqiyatli o'zgartirildi",
            message=f"""
            Assalomu alaykum,

            Sizning akkauntingiz paroli muvaffaqiyatli o'zgartirildi.

            Vaqt: {now().strftime('%Y-%m-%d %H:%M')}
            IP manzil: {ip}
            Qurilma: {user_agent}

            Agar bu amalni siz bajarmagan bo'lsangiz:
            - darhol parolingizni o'zgartiring
            - support bilan bog'laning

            Bu xabar xavfsizlik maqsadida yuborildi.
            """.strip(),
            to_email=user.email,
        )

        messages.success(
            self.request,
            "Parolingiz muvaffaqiyatli o'zgartirildi. Hisobingiz endi xavfsiz")
        return super().form_valid(form)
