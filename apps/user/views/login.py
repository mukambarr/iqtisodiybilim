from django.contrib import messages
from django.contrib.auth import login

from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic.edit import FormView


from ..forms.login import (
    LoginForm,
)


class LoginView(FormView):
    template_name = "login.html"
    form_class = LoginForm
    success_url = reverse_lazy("user:my_profile")

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            messages.info(request, "Siz allaqachon tizimga kirgansiz!")
            return redirect(self.success_url)

        return super().dispatch(request, *args, **kwargs)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["request"] = self.request
        return kwargs

    def form_valid(self, form):
        user = form.get_user()

        login(self.request, user)

        messages.success(
            self.request,
            "Xush kelibsiz! Siz muvaffaqiyatli tizimga kirdingiz"
        )
        return redirect(self.success_url)

    def form_invalid(self, form):
        messages.error(
            self.request,
            "Kiritilgan ma'lumotlar noto'g'ri. Iltimos, qayta urinib ko'ring"
        )
        return super().form_invalid(form)
