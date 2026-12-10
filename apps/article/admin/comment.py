from django.contrib import admin
from ..models.comment import Comment


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'article__title', 'user__email', 'rate', 'created_at',)
    search_fields = ('article__title', 'user__email', 'rate',)
    autocomplete_fields = ('user', 'article',)
    list_filter = ('rate',)

    def has_add_permission(self, request, obj=None):
        return False

    def has_change_permission(self, request, obj=None):
        return False
