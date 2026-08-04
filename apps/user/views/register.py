from django.views.generic.edit import FormView

from django.contrib import messages
from django.shortcuts import redirect

from django.urls import reverse_lazy

from ..forms.register import RegisterForm
from django.contrib.auth import login


class RegisterView(FormView):
    template_name = 'register.html'
    form_class = RegisterForm
    success_url = reverse_lazy('user:my_profile')

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            messages.info(request, "Siz allaqachon tizimga kirgansiz!")
            return redirect(self.success_url)

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        user = form.save(commit=False)

        user.set_password(form.cleaned_data['password'])
        user.save()

        login(self.request, user)

        messages.success(
            self.request,
            "Ro'yxatdan o'tish yakunlash uchun tasdiqlash havolasi emailingizga yuborildi")
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(
            self.request,
            "Kiritilgan ma'lumotlarda xatolik bor. Iltimos, tekshirib qayta urinib ko'ring")
        return super().form_invalid(form)
