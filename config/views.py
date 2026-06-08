import time

from django.contrib import messages
from django.contrib.auth.views import PasswordResetView, PasswordResetConfirmView
from django.shortcuts import redirect
from django.views import View
from django.urls import reverse_lazy
from django.template.loader import render_to_string
from django.utils.timezone import now

from .forms import CustomPasswordResetForm
from apps.user.utils.rate_limit import SimpleRateLimit
from apps.common.utils.async_send_email import async_send_email
from apps.common.utils.network import get_client_ip


class CustomPasswordResetView(PasswordResetView):
    form_class = CustomPasswordResetForm

    template_name = "registration/password_reset_form.html"
    success_url = reverse_lazy("password_reset_done")

    rate_limiter = SimpleRateLimit(limit=3, window=60)

    def dispatch(self, request, *args, **kwargs):
        ip = get_client_ip(request)
        key = f"password_reset_{ip}"

        if self.rate_limiter.is_limited(request, key):
            messages.error(
                request,
                "Juda ko'p urinish amalga oshirildi. Iltimos, 1 daqiqa kutib, qayta urinib ko'ring")
            return redirect("password_reset")

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        self.request.session['reset_email'] = form.cleaned_data['email']
        self.request.session['last_reset_time'] = time.time()
        return super().form_valid(form)


class PasswordResetResendView(View):
    def get(self, request):
        last_sent = request.session.get('last_reset_time', 0)
        email = request.session.get('reset_email', None)

        if time.time() - last_sent < 60:
            messages.error(request, "Iltimos, 60 soniya kutib, qayta urinib ko'ring")
            return redirect('password_reset_done')

        request.session['last_reset_time'] = time.time()

        if not email:
            messages.error(
                request,
                "So'rov muddati tugagan. Iltimos, qaytadan urinib ko'ring")
            return redirect('password_reset')

        form = CustomPasswordResetForm({'email': email})

        if form.is_valid():
            form.save(
                request=request,
                use_https=request.is_secure(),
                from_email=None,
                email_template_name='registration/password_reset_email.html'
            )

            messages.success(
                request,
                "Agar kiritilgan email manzil tizimda mavjud bo'lsa, parolni tiklash bo'yicha ko'rsatmalar yuborildi")

        return redirect('password_reset_done')


class CustomPasswordResetConfirmView(PasswordResetConfirmView):
    def form_valid(self, form):
        response = super().form_valid(form)
        request = self.request
        user = form.user

        request.session.pop('reset_email', None)
        request.session.pop('last_reset_time', None)

        ip = get_client_ip(self.request)
        user_agent = request.META.get("HTTP_USER_AGENT")

        message = f"""
        Assalomu alaykum,

        Sizning akkauntingiz paroli muvaffaqiyatli o'zgartirildi.

        Vaqt: {now().strftime('%d-%m-%Y %H:%M')}
        IP manzil: {ip}
        Qurilma: {user_agent}

        Agar bu amalni siz bajarmagan bo'lsangiz, iltimos darhol parolingizni qayta o'zgartiring va support bilan bog'laning.

        Bu xabar xavfsizlik maqsadida yuborildi.
        """.strip()

        html_message = render_to_string("registration/password_changed.html", {
            "user": user,
            "time": now().strftime('%d-%m-%Y %H:%M'),
            'ip': ip,
            'user_agent': user_agent,
        })

        async_send_email(
            subject="Parolingiz muvaffaqiyatli o'zgartirildi",
            message=message,
            to_email=user.email,
            html_message=html_message,
        )

        return response
