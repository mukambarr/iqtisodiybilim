from django.contrib import admin
from ..models.event import Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
<<<<<<< HEAD
    list_display = ('id', 'title', 'event_date', 'created_at',)
=======
    list_display = ('id', 'title', "created_at",)
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
    search_fields = ('title',)
    prepopulated_fields = {'slug': ('title',)}
