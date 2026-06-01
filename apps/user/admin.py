from django.contrib import admin

from django.utils.html import format_html

from django.contrib.auth.admin import UserAdmin

from .models import (
    CustomUser,
    Agent,
    Profile,
)


admin.site.site_header = "iqtisodiybilim.uz Admin Dashboard"
admin.site.site_title = "iqtisodiybilim.uz Admin Dashboard"
admin.site.index_title = "iqtisodiybilim.uz Admin Dashboard'iga xush kelibsiz!"
admin.site.empty_value_display = "Mavjud emas"


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = (
        'id',
        'email',
        'is_staff',
        'is_superuser',
        'is_active',
        'date_joined',
        'last_login'
    )
    ordering = ('email',)
    filter_horizontal = ('user_permissions', 'groups',)
    list_filter = ('is_active', 'is_superuser', 'is_staff')
    search_fields = ('email',)
    fieldsets = (
        ('Login', {
            'fields': ('email', 'password',),
            'classes': ('wide',),
        }),
        ("Permissions", {
            'fields': ('is_superuser', 'is_staff', 'is_active',),
            'classes': ('wide',),
        }),
        ("User Permissions and Groups", {
            'fields': ('groups', 'user_permissions',),
            'classes': ('wide',),
        }),
    )
    add_fieldsets = (
        ('Create Super User', {
            'fields': ('email',),
            'classes': ('wide',),
        }),
        ('Passwords', {
            'fields': ('password1', 'password2',),
            'classes': ('wide',),
        }),
        ("Permissions", {
            'fields': ('is_superuser', 'is_staff', 'is_active',),
            'classes': ('wide',),
        }),
        ("User Permissions and Groups", {
            'fields': ('groups', 'user_permissions',),
            'classes': ('wide',),
        }),
    )


@admin.register(Agent)
class AgentAdmin(admin.ModelAdmin):
    search_fields = ('full_name', 'job')
    list_display = ('id', 'full_name', 'job')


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
