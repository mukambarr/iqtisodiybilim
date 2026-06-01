from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.mixins import LoginRequiredMixin

from django.urls import reverse_lazy
from django.views.generic.edit import FormView

from ..forms.change_password import (
    ChangePasswordForm,
)


class ChangePasswordView(LoginRequiredMixin, FormView):
    template_name = "pages/change_password.html"
    form_class = ChangePasswordForm
    success_url = reverse_lazy("user:my-profile")
    login_url = reverse_lazy("user:login")

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

    def form_valid(self, form):
        user = self.request.user
        user.set_password(form.cleaned_data["new_password"])
        user.save()

        update_session_auth_hash(self.request, user)

        messages.success(
            self.request, "Parolingiz muvaffaqiyatli o'zgartirildi")
        return super().form_valid(form)
