from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.views import View
from ..models.saved_basket import SavedBasketItem
from ..utils.article import get_reading_time


class SavedArticlesView(LoginRequiredMixin, View):
    def get(self, request):
        items = list(
            SavedBasketItem.objects.filter(saved_basket__user=request.user)
            .select_related('article', 'article__author', 'article__category')
            .prefetch_related('article__tags')
            .order_by('-created_at')
        )

        for item in items:
            item.reading_time = get_reading_time(item.article)

        items_count = len(items)

        if items_count == 0:
            messages.info(request, "Sizda saqlangan maqolalar yo'q")

        context = {
            "items": items,
            "items_count": items_count,
        }

        return render(request, 'saved_articles.html', context)
