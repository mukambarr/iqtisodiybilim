from apps.article.models.saved_basket import SavedBasketItem


def get_saved_articles_count(request):
    return SavedBasketItem.objects.filter(saved_basket__user=request.user).count()
