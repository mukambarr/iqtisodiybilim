from django.contrib import messages
<<<<<<< HEAD
from django.contrib.auth.mixins import LoginRequiredMixin
=======
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
from django.shortcuts import render
from django.views import View
from ..models.saved_basket import SavedBasketItem
from ..utils.article import get_reading_time


<<<<<<< HEAD
class SavedArticlesView(LoginRequiredMixin, View):
=======
class SavedArticlesView(View):
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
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
