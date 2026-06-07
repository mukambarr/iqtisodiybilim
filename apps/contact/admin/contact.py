from django.contrib import admin

from ..models.contact import Contact


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'full_name',
        'email',
        'telegram_username',
        'instagram_username',
        'phone_number',
        'subject',
        'created_at',
    )
    search_fields = (
        'full_name',
        'email',
        'telegram_username',
        'instagram_username',
        'phone_number',
        'subject',
    )
