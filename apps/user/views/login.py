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
            messages.info(request, "Profilingizga xush kelibsiz")
            return redirect(self.success_url)

        return super().dispatch(request, *args, **kwargs)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["request"] = self.request
        return kwargs

    def form_valid(self, form):
        user = form.get_user()

        login(self.request, user)

        messages.success(self.request,"Profilingizga xush kelibsiz")
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, "Email yoki parol xato")
        return super().form_invalid(form)
