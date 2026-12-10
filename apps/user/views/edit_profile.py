from django.contrib import messages
<<<<<<< HEAD
from django.contrib.auth.mixins import LoginRequiredMixin
=======
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
from django.urls import reverse_lazy
from django.views.generic.edit import UpdateView
from ..forms.edit_profile import EditProfileForm


<<<<<<< HEAD
class EditProfileView(LoginRequiredMixin, UpdateView):
=======
class EditProfileView(UpdateView):
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
    template_name = "edit_profile.html"
    form_class = EditProfileForm
    success_url = reverse_lazy("my_profile")

    def get_object(self):
        return self.request.user.profile

    def form_valid(self, form):
        messages.success(self.request, "Profil yangilandi")
        return super().form_valid(form)
