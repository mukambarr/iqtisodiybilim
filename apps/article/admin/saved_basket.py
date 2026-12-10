from django.contrib import admin
from ..models.saved_basket import SavedBasket


@admin.register(SavedBasket)
class SavedBasketAdmin(admin.ModelAdmin):
    list_display = ('id', 'user__email',)
    search_fields = ('user__email',)
    autocomplete_fields = ('user',)

    def has_add_permission(self, request, obj=None):
        return False
    
    def has_change_permission(self, request, obj=None):
        return False
