from django.contrib import admin

from ..models.agents import Agent


@admin.register(Agent)
class AgentAdmin(admin.ModelAdmin):
    search_fields = ('full_name', 'job')
    list_display = ('id', 'full_name', 'job')
