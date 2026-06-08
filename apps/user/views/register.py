import time

from django.views.generic.edit import FormView

from django.contrib import messages
from django.shortcuts import redirect

from django.urls import reverse_lazy

from ..forms.register import RegisterForm
from ..utils.send_verification_link import send_verification_link
from ..utils.rate_limit import SimpleRateLimit
from apps.common.utils.network import get_client_ip


class RegisterView(FormView):
    template_name = 'pages/register.html'
    form_class = RegisterForm
    success_url = reverse_lazy('user:verify-email-sent')
    dispatch_url = 'user:my-profile'

    rate_limiter = SimpleRateLimit(limit=3, window=60)

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect(self.dispatch_url)

        ip = get_client_ip(request)
        key = f"register_rate_{ip}"

        if self.rate_limiter.is_limited(request, key):
            messages.error(
                request,
                "Xavfsizlik sababli ro'yxatdan o'tish vaqtincha cheklangan. Iltimos, keyinroq urinib ko'ring")
            return redirect("user:register")

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        user = form.save(commit=False)

        user.set_password(form.cleaned_data['password'])
        user.is_active = False
        user.save()

        self.request.session['pending_verify_user_id'] = user.pk
        self.request.session['verify_email'] = user.email
        self.request.session['verify_time'] = time.time()

        send_verification_link(self.request, user)

        messages.success(
            self.request,
            "Ro'yxatdan o'tish yakunlash uchun tasdiqlash havolasi emailingizga yuborildi")
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(
            self.request,
            "Kiritilgan ma'lumotlarda xatolik bor. Iltimos, tekshirib qayta urinib ko'ring")
        return super().form_invalid(form)
