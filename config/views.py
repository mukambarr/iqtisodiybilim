import time

from django.contrib import messages
from django.shortcuts import redirect
from django.views import View
from django.contrib.auth.views import PasswordResetView, PasswordResetConfirmView
from django.urls import reverse_lazy

from .forms import CustomPasswordResetForm
from apps.user.utils.rate_limit import SimpleRateLimit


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

        self.request.session.pop('reset_email', None)
        self.request.session.pop('last_reset_time', None)

        return response
