from django.contrib import admin

from django.contrib.auth.admin import UserAdmin

from ..models.custom_user import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = (
        'id',
        'email',
        'is_2fa_enabled',
        'is_staff',
        'is_superuser',
        'is_active',
        'date_joined',
        'last_login'
    )
    ordering = ('email',)
    filter_horizontal = ('user_permissions', 'groups',)
    list_filter = ('is_active', 'is_superuser', 'is_staff', 'is_2fa_enabled')
    search_fields = ('email',)
    fieldsets = (
        ('Login', {
            'fields': ('email', 'password',),
            'classes': ('wide',),
        }),
        ("Permissions", {
            'fields': ('is_superuser', 'is_staff', 'is_active', 'is_2fa_enabled',),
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
            'fields': ('is_superuser', 'is_staff', 'is_active', 'is_2fa_enabled',),
            'classes': ('wide',),
        }),
        ("User Permissions and Groups", {
            'fields': ('groups', 'user_permissions',),
            'classes': ('wide',),
        }),
    )
