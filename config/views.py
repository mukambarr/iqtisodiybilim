import time

from django.contrib import messages
from django.shortcuts import redirect
from django.views import View
from django.contrib.auth.views import PasswordResetView, PasswordResetConfirmView
from django.urls import reverse_lazy

from .forms import CustomPasswordResetForm


class CustomPasswordResetView(PasswordResetView):
    form_class = CustomPasswordResetForm

    template_name = "registration/password_reset_form.html"
    success_url = reverse_lazy("password_reset_done")

    def form_valid(self, form):
        self.request.session['reset_email'] = form.cleaned_data['email']
        self.request.session['last_reset_time'] = time.time()
        return super().form_valid(form)


class PasswordResetResendView(View):
    def get(self, request):
        last_sent = request.session.get('last_reset_time', 0)
        email = request.session.get('reset_email')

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
