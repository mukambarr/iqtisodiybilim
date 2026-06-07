from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin

from django.urls import reverse_lazy
from django.views.generic.edit import FormView

from ..forms.change_email import ChangeEmailForm
from ..utils.change_email_verification_link import send_change_email_verification_link


class ChangeEmailView(LoginRequiredMixin, FormView):
    template_name = "pages/change_email.html"
    form_class = ChangeEmailForm
    success_url = reverse_lazy("user:change-email-sent")
    login_url = reverse_lazy("user:login")

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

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
            "Tasdiqlash havolasi yangi emailingizga yuborildi"
        )

        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, "Iltimos, xatolarni tuzating")
        return super().form_invalid(form)
