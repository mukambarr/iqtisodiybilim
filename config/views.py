import time

from django.contrib import messages
from django.shortcuts import redirect
from django.views import View
from django.contrib.auth.views import PasswordResetView, PasswordResetConfirmView
from django.urls import reverse_lazy
from django.template.loader import render_to_string
from django.utils.timezone import now

from .forms import CustomPasswordResetForm
from apps.user.utils.rate_limit import SimpleRateLimit
from apps.common.utils.async_send_email import async_send_email


class CustomPasswordResetView(PasswordResetView):
    form_class = CustomPasswordResetForm

    template_name = "registration/password_reset_form.html"
    success_url = reverse_lazy("password_reset_done")

    rate_limiter = SimpleRateLimit(limit=3, window=60)

    def dispatch(self, request, *args, **kwargs):
        ip = request.META.get("REMOTE_ADDR")
        key = f"password_reset_{ip}"

        if self.rate_limiter.is_limited(request, key):
            messages.error(
                request,
                "Juda ko'p urinish. 1 daqiqa kuting va qayta urinib ko'ring."
            )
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
            messages.error(request, "60 soniya kuting")
            return redirect('password_reset_done')

        request.session['last_reset_time'] = time.time()

        if not email:
            messages.error(request, "Email topilmadi")
            return redirect('password_reset')

        form = CustomPasswordResetForm({'email': email})

        if form.is_valid():
            form.save(
                request=request,
                use_https=request.is_secure(),
                from_email=None,
                email_template_name='registration/password_reset_email.html'
            )

            messages.success(request, "Email qayta yuborildi")

        return redirect('password_reset_done')


class CustomPasswordResetConfirmView(PasswordResetConfirmView):
    def form_valid(self, form):
        response = super().form_valid(form)
        request = self.request
        user = form.user

        request.session.pop('reset_email', None)
        request.session.pop('last_reset_time', None)

        ip = request.META.get("REMOTE_ADDR")
        user_agent = request.META.get("HTTP_USER_AGENT")

        message = f"""
        Assalomu alaykum,

        Sizning parolingiz muvaffaqiyatli o'zgartirildi.

        IP: {ip}
        Device: {user_agent}

        Vaqt: {now().strftime('%Y-%m-%d %H:%M:%S')}

        Agar bu amalni siz bajarmagan bo'lsangiz, darhol support bilan bog'laning.
        """.strip()

        html_message = render_to_string("emails/password_changed.html", {
            "user": user,
            "time": now(),
            'ip': ip,
            'user_agent': user_agent,
        })

        async_send_email(
            subject="Parolingiz o'zgartirildi",
            message=message,
            to_email=user.email,
            html_message=html_message,
        )

        return response
