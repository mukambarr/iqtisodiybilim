from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views import View
from ..models.article import Article
from ..models.saved_basket import SavedBasket, SavedBasketItem


class ToggleSaveArticleView(View):
    def post(self, request, article_id):
        article = get_object_or_404(Article, id=article_id)

        basket, _ = SavedBasket.objects.get_or_create(user=request.user)

        deleted_count, _ = SavedBasketItem.objects.filter(
            saved_basket=basket, article=article
        ).delete()

        if deleted_count:
            messages.success(request, "Maqola saqlanganlardan olib tashlandi")

            if not basket.items.exists():
                basket.delete()
        else:
            SavedBasketItem.objects.create(
                saved_basket=basket, article=article)
            messages.success(request, "Maqola saqlab qo'yildi")

        return redirect(request.META.get('HTTP_REFERER', '/'))


class SavedArticlesView(View):
    def _get_reading_time_by_description_len(self, article):
        words = len(article.description.split()) if article.description else 0
        return max(1, round(words / 200))

    def get(self, request):
        items = list(
            SavedBasketItem.objects.filter(saved_basket__user=request.user)
            .select_related('article', 'article__author', 'article__category')
            .prefetch_related('article__tags')
            .order_by('-created_at')
        )

        for item in items:
            item.reading_time = self._get_reading_time_by_description_len(item.article)

        items_count = len(items)

        if items_count == 0:
            messages.info(request, "Sizda saqlangan maqolalar yo'q")

        context = {
            "items": items,
            "items_count": items_count,
        }

        return render(request, 'saved_articles.html', context)
