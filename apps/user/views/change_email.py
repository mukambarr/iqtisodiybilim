from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin

from django.urls import reverse_lazy
from django.shortcuts import redirect
from django.views.generic.edit import FormView

from ..forms.change_email import ChangeEmailForm
from ..utils.change_email_verification_link import send_change_email_verification_link
from ..utils.rate_limit import SimpleRateLimit
from apps.common.utils.network import get_client_ip


class ChangeEmailView(LoginRequiredMixin, FormView):
    template_name = "pages/change_email.html"
    form_class = ChangeEmailForm
    success_url = reverse_lazy("user:change-email-sent")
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
            return redirect("user:change-email")

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        new_email = form.cleaned_data["email"]

        self.request.session["new_email"] = new_email

        send_change_email_verification_link(
            request=self.request,
            user=self.request.user,
            new_email=new_email
        )

        messages.success(
            self.request,
            "Yangi emailingizga tasdiqlash havolasi yuborildi. Iltimos, emailingizni tekshirib ko'ring"
        )

        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(
            self.request,
            "Iltimos, kiritilgan ma'lumotlarni tekshirib qayta urinib ko'ring")
        return super().form_invalid(form)
