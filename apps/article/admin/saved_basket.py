from django.contrib import admin

from ..models.saved_basket import (
    SavedBasket,
    SavedBasketItem,
)


@admin.register(SavedBasket)
class SavedBasketAdmin(admin.ModelAdmin):
    list_display = ('id', 'user__email', 'created_at')
    search_fields = ('user__email',)
    autocomplete_fields = ('user',)


@admin.register(SavedBasketItem)
class SavedBasketItemAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'saved_basket__user__email',
        'article__title',
        'added_at',
    )
    search_fields = (
        'saved_basket__user__email',
        'article__title',
    )
    autocomplete_fields = (
        'saved_basket',
        'article',
    )
