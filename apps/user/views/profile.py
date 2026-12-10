from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView
from ..utils.saved_count import get_saved_articles_count

class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = "my_profile.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['saved_count'] = get_saved_articles_count(self.request)
        return context
