from django.contrib import admin

from django.utils.html import format_html

from ..models.profile import (
    Profile,
)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    search_fields = ('first_name', 'last_name')
    list_display = (
        'id',
        "user__email",
        'first_name',
        'last_name',
        'image_preview',
        'short_bio',
    )
    autocomplete_fields = ('user',)

    def image_preview(self, obj):
        if obj.profile_image:
            return format_html(
                '<img src="{}" width="50" height="50" style="object-fit: cover; border-radius: 50%;">',
                obj.profile_image.url
            )
        return "No Image"

    image_preview.short_description = "Profile Image"

    def short_bio(self, obj):
        if obj.bio:
            return obj.bio[:50] + "..." if len(obj.bio) > 50 else obj.bio
        return "No Bio"

    short_bio.short_description = "Bio"
