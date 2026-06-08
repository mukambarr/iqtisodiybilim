from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic.edit import UpdateView
from ..forms.change_profile import ChangeProfileForm


class ChangeProfileView(LoginRequiredMixin, UpdateView):
    template_name = "pages/change_profile.html"
    form_class = ChangeProfileForm
    success_url = reverse_lazy("user:my-profile")
    login_url = reverse_lazy("user:login")

    def get_object(self):
        return self.request.user.profile

    def form_valid(self, form):
        messages.success(self.request, "Profilingiz muvaffaqiyatli yangilandi")
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(
            self.request,
            "Iltimos, ma'lumotlarni tekshirib, xatolarni to'g'rilang")
        return super().form_invalid(form)
