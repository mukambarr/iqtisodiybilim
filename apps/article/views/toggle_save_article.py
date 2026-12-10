from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.views import View
from ..models.article import Article
from ..models.saved_basket import SavedBasket, SavedBasketItem


class ToggleSaveArticleView(LoginRequiredMixin, View):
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
