from django.contrib import admin
from ..models.event import Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'event_date', 'created_at',)
    search_fields = ('title',)
    prepopulated_fields = {'slug': ('title',)}
