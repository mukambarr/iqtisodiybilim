from django.views.generic.edit import FormView

from django.contrib.auth import login
from django.contrib import messages

from django.urls import reverse_lazy

from ..forms.register import RegisterForm


class RegisterView(FormView):
    template_name = 'pages/register.html'
    form_class = RegisterForm
    success_url = reverse_lazy('user:my-profile')

    def form_valid(self, form):
        user = form.save(commit=False)

        user.set_password(form.cleaned_data['password'])
        user.save()

        login(self.request, user)

        remember_me = form.cleaned_data.get('remember_me')

        if remember_me:
            self.request.session.set_expiry(1209600)  # 14 days
        else:
            self.request.session.set_expiry(604800)   # 7 days

        messages.success(self.request, "Ro'yxatdan o'tish muvaffaqiyatli!")

        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, "Formada xatolik bor")
        return super().form_invalid(form)
