from django.contrib import admin

from ..models.categories import Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'title')
    search_fields = ('title',)
    prepopulated_fields = {'slug': ("title",)}
