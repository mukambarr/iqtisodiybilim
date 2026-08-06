from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic.edit import UpdateView
from ..forms.change_profile import ChangeProfileForm


class ChangeProfileView(UpdateView):
    template_name = "change_profile.html"
    form_class = ChangeProfileForm
    success_url = reverse_lazy("my_profile")

    def get_object(self):
        return self.request.user.profile

    def form_valid(self, form):
        messages.success(self.request, "Profil yangilandi")
        return super().form_valid(form)
