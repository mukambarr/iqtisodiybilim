# Django core

from django.contrib import messages
from django.contrib.auth import login, logout, update_session_auth_hash, get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LogoutView

from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import TemplateView
from django.views.generic.edit import FormView, UpdateView
from apps.article.models import SavedBasketItem


# Local apps
from .forms import (
    ChangeProfileForm,
    RegisterForm,
    LoginForm,
    ChangeEmailForm,
    ChangePasswordForm,
)


User = get_user_model()


class RegisterView(FormView):
    template_name = 'pages/register.html'
    form_class = RegisterForm
    success_url = reverse_lazy('user:dashboard')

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


class LoginView(FormView):
    template_name = "pages/login.html"
    form_class = LoginForm
    url = reverse_lazy("user:dashboard")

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


class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = "pages/dashboard.html"
    login_url = reverse_lazy("user:login")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['saved_count'] = SavedBasketItem.objects.filter(
            saved_basket__user=self.request.user
        ).count()
        return context


class CustomLogoutView(LogoutView):
    next_page = reverse_lazy("article:home")

    def dispatch(self, request, *args, **kwargs):
        messages.success(request, "Siz tizimdan muvaffaqiyatli chiqdingiz")
        return super().dispatch(request, *args, **kwargs)


class DeleteAccountView(LoginRequiredMixin, View):
    login_url = reverse_lazy("user:login")

    def get(self, request):
        # render confirmation page
        return render(request, 'pages/confirm_delete.html')

    def post(self, request):
        user = request.user
        logout(request)
        user.delete()
        messages.success(
            request, "Sizning hisobingiz muvaffaqiyatli o'chirildi")
        return redirect('article:home')


class ChangeProfileView(LoginRequiredMixin, UpdateView):
    template_name = "pages/change_profile.html"
    form_class = ChangeProfileForm
    success_url = reverse_lazy("user:dashboard")
    login_url = reverse_lazy("user:login")

    def get_object(self):
        return self.request.user.profile

    def form_valid(self, form):
        messages.success(self.request, "Profil muvaffaqiyatli yangilandi")
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, "Quyidagi xatolarni tuzating")
        return super().form_invalid(form)


class ChangeEmailView(LoginRequiredMixin, FormView):
    template_name = "pages/change_email.html"
    form_class = ChangeEmailForm
    success_url = reverse_lazy("user:dashboard")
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


class ChangePasswordView(LoginRequiredMixin, FormView):
    template_name = "pages/change_password.html"
    form_class = ChangePasswordForm
    success_url = reverse_lazy("user:dashboard")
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
