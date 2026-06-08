import hashlib

from django.contrib import messages
from django.contrib.auth import login

from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic.edit import FormView
from django.utils import timezone

from ..utils.rate_limit import SimpleRateLimit
from ..utils.generate_code import generate_6_digit_code
from apps.common.utils.async_send_email import async_send_email
from apps.common.utils.network import get_client_ip

from ..models.two_fa import TwoFACode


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
            messages.error(
                request,
                "Xavfsizlik sababli login urinishlari vaqtincha cheklangan. Iltimos, 1 daqiqa kuting")
            return redirect("user:login")

        return super().dispatch(request, *args, **kwargs)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["request"] = self.request
        return kwargs

    def form_valid(self, form):
        user = form.get_user()

        if user.is_2fa_enabled:
            TwoFACode.objects.filter(user=user).delete()

            code = generate_6_digit_code()
            hashed_code = hashlib.sha256(code.encode()).hexdigest()

            TwoFACode.objects.create(user=user, code=hashed_code)

            async_send_email(
                subject="Tasdiqlash kodi",
                message=f"""
                Assalomu alaykum,

                Tizimga kirish uchun tasdiqlash kodingiz:

                {code}

                Kod 5 daqiqa davomida amal qiladi.
                Agar bu siz bo'lmasangiz, ushbu xabarni e'tiborsiz qoldiring.
                """.strip(),
                to_email=user.email,
            )

            self.request.session['pre_2fa_user_id'] = user.id
            self.request.session['pre_2fa_remember_me'] = form.cleaned_data.get(
                'remember_me', False)

            return redirect('user:login-verify')

        login(self.request, user)

        if form.cleaned_data.get("remember_me"):
            self.request.session.set_expiry(1209600)  # 2 hafta
        else:
            self.request.session.set_expiry(0)  # browser yopilganda logout

        ip = get_client_ip(self.request)
        user_agent = self.request.META.get("HTTP_USER_AGENT")

        async_send_email(
            subject="Xavfsizlik ogohlantirishi: yangi login aniqlandi",
            message=f"""
            Assalomu alaykum,

            Sizning akkauntingizga yangi qurilmadan kirish amalga oshirildi.

            IP manzil: {ip}
            Qurilma: {user_agent}
            Vaqt: {timezone.now().strftime('%Y-%m-%d %H:%M')}

            Agar bu siz bo'lmasangiz:
                - darhol parolingizni o'zgartiring
                - barcha faol sessiyalarni tekshiring
                - support bilan bog'laning

            Bu xabar xavfsizlik maqsadida yuborildi.
            """.strip(),
            to_email=user.email,
        )

        messages.success(
            self.request,
            "Xush kelibsiz! Siz muvaffaqiyatli tizimga kirdingiz"
        )
        return redirect(self.url)

    def form_invalid(self, form):
        messages.error(
            self.request,
            "Kiritilgan ma'lumotlar noto'g'ri. Iltimos, qayta urinib ko'ring"
        )
        return super().form_invalid(form)
