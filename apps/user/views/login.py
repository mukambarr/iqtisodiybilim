from django.contrib import messages
from django.contrib.auth import login

from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic.edit import FormView

from ..utils.rate_limit import SimpleRateLimit
from apps.common.utils.async_send_email import async_send_email
from apps.common.utils.network import get_client_ip


from ..forms.login import (
    LoginForm,
)


class LoginView(FormView):
    template_name = "pages/login.html"
    form_class = LoginForm
    url = reverse_lazy("user:my-profile")

    rate_limiter = SimpleRateLimit(limit=5, window=60)

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            messages.info(request, "Siz allaqachon tizimga kirgansiz!")
            return redirect(self.url)

        ip = get_client_ip(request)
        key = f"login_rate_{ip}"

        if self.rate_limiter.is_limited(request, key):
            messages.error(request, "Juda ko'p urinish. 1 daqiqa kuting.")
            return redirect("user:login")

        return super().dispatch(request, *args, **kwargs)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["request"] = self.request
        return kwargs

    def form_valid(self, form):
        user = form.get_user()
        login(self.request, user)

        if form.cleaned_data.get("remember_me"):
            self.request.session.set_expiry(1209600)  # 2 hafta
        else:
            self.request.session.set_expiry(0)  # browser yopilganda logout

        ip = get_client_ip(self.request)
        user_agent = self.request.META.get("HTTP_USER_AGENT")

        async_send_email(
            subject="Akkauntga kirish amalga oshirildi",
            message=f"""
            Assalomu alaykum,

            Sizning akkauntingizga kirish amalga oshirildi.

            IP manzil: {ip}
            Qurilma: {user_agent}

            Agar bu siz bo'lmasangiz:
                - darhol parolingizni o'zgartiring
                - support bilan bog'laning
            """.strip(),
            to_email=user.email,
        )

        messages.success(
            self.request,
            "Kirish muvaffaqiyatli! qaytib kelganingizdan xursandmiz"
        )
        return redirect(self.url)

    def form_invalid(self, form):
        messages.error(
            self.request,
            "Yaroqsiz email yoki parol"
        )
        return super().form_invalid(form)
