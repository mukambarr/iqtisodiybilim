from django.contrib import messages
<<<<<<< HEAD
from django.contrib.auth.mixins import LoginRequiredMixin
=======
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
from django.shortcuts import get_object_or_404, redirect
from django.views import View
from ..models.article import Article
from ..models.saved_basket import SavedBasket, SavedBasketItem


<<<<<<< HEAD
class ToggleSaveArticleView(LoginRequiredMixin, View):
=======
class ToggleSaveArticleView(View):
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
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
