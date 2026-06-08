from django.views import View
from django.shortcuts import render, redirect
from django.contrib.auth.mixins import LoginRequiredMixin


class ToggleTwoFactorAuth(LoginRequiredMixin, View):
    template_name = 'two_fa/toggle_two_fa.html'
    login_url = 'user:login'

    def get(self, request):
        user = request.user
        two_factor_status = user.is_2fa_enabled

        return render(
            request,
            self.template_name,
            {"two_factor_status": two_factor_status}
        )

    def post(self, request):
        user = request.user

        user.is_2fa_enabled = not user.is_2fa_enabled

        user.save(update_fields=['is_2fa_enabled'])

        return redirect('user:my-profile')
