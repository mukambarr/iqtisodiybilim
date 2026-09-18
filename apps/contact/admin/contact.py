from django.contrib import admin
from ..models.contact import Contact


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'full_name',
        'email',
        'telegram_username',
        'created_at',
    )
    search_fields = (
        'full_name',
        'email',
        'telegram_username',
    )

    def has_change_permission(self, request, obj=None):
        return False

    def has_add_permission(self, request):
        return False
