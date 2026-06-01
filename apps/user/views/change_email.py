from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin

from django.urls import reverse_lazy
from django.views.generic.edit import FormView

from ..forms.change_email import (
    ChangeEmailForm,
)


class ChangeEmailView(LoginRequiredMixin, FormView):
    template_name = "pages/change_email.html"
    form_class = ChangeEmailForm
    success_url = reverse_lazy("user:my-profile")
    login_url = reverse_lazy("user:login")

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

    def form_valid(self, form):
        self.request.user.email = form.cleaned_data["email"]
        self.request.user.save(update_fields=["email"])

        messages.success(
            self.request,
            "Sizning elektron pochta manzilingiz muvaffaqiyatli yangilandi"
        )
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, "Iltimos, xatolarni tuzating")
        return super().form_invalid(form)
