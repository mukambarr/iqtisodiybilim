from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.conf import settings
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.generic.edit import FormView
from ..forms.login import LoginForm


class LoginView(FormView):
    template_name = "login.html"
    form_class = LoginForm

    def get_success_url(self):
        next_url = self.request.GET.get('next')
        
        if next_url:
            is_safe = url_has_allowed_host_and_scheme(
                url=next_url,
                allowed_hosts={self.request.get_host()},
                require_https=self.request.is_secure(),
            )
            if is_safe:
                return next_url
        
        return reverse_lazy(settings.LOGIN_REDIRECT_URL)

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            messages.info(request, "Profilingizga xush kelibsiz")
            return redirect(self.get_success_url())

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
