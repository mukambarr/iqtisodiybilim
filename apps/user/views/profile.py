from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView
from apps.article.models import SavedBasketItem


class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = "my_profile.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['saved_count'] = SavedBasketItem.objects.filter(
            saved_basket__user=self.request.user
        ).count()
        return context
