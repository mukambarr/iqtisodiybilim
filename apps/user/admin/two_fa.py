from django.contrib import admin

from ..models.two_fa import TwoFACode


@admin.register(TwoFACode)
class TwoFACodeAdmin(admin.ModelAdmin):
    list_display = ('user', 'created_at', 'expires_at', 'is_used', 'attempts')
    list_filter = ('is_used',)
    search_fields = ('user__email',)
    readonly_fields = ('user', 'code', 'created_at', 'expires_at', 'attempts')
