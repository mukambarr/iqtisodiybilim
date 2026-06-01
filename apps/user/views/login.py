from django.contrib import messages
from django.contrib.auth import login

from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic.edit import FormView


from ..forms.login import (
    LoginForm,
)


class LoginView(FormView):
    template_name = "pages/login.html"
    form_class = LoginForm
    url = reverse_lazy("user:my-profile")

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            messages.info(request, "Siz allaqachon tizimga kirgansiz!")
            return redirect(self.url)
        return super().dispatch(request, *args, **kwargs)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["request"] = self.request
        return kwargs

    def form_valid(self, form):
        user = form.get_user()
        login(self.request, user)

        if form.cleaned_data.get("remember_me"):
            self.request.session.set_expiry(1209600)  # 2 hafta
        else:
            self.request.session.set_expiry(0)  # browser yopilganda logout

        messages.success(
            self.request,
            "Kirish muvaffaqiyatli! qaytib kelganingizdan xursandmiz"
        )
        return redirect(self.url)

    def form_invalid(self, form):
        messages.error(
            self.request,
            "Yaroqsiz email yoki parol"
        )
        return super().form_invalid(form)
