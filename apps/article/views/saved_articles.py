from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin

from ..models.article import Article
from ..models.saved_basket import SavedBasket, SavedBasketItem


class ToggleSaveArticleView(LoginRequiredMixin, View):
    login_url = reverse_lazy('user:login')

    def post(self, request, article_id):
        article = get_object_or_404(Article.objects.select_related(
            'author', 'category').prefetch_related("tags"), id=article_id)

        basket, created = SavedBasket.objects.get_or_create(user=request.user)

        saved_item = SavedBasketItem.objects.filter(
            saved_basket=basket, article=article)

        if saved_item.exists():
            saved_item.delete()
            messages.success(request, "Maqola saqlanganlardan olib tashlandi")

            if not basket.items.exists():
                basket.delete()

        else:
            SavedBasketItem.objects.create(
                saved_basket=basket, article=article)
            messages.success(request, "Maqola saqlab qo'yildi")

        return redirect(request.META.get('HTTP_REFERER', '/'))


class SavedArticlesView(LoginRequiredMixin, View):
    login_url = reverse_lazy('user:login')

    def get(self, request):
        basket = SavedBasket.objects.filter(user=request.user).first()

        items = SavedBasketItem.objects.filter(
            saved_basket=basket
        ).select_related("article", "article__author", "article__category")

        items_count = items.count()

        if items_count == 0:
            messages.info(request, "Sizda saqlangan maqolalar yo'q")

        context = {
            "items": items,
            "items_count": items_count,
        }

        return render(request, 'pages/saved_articles.html', context)
