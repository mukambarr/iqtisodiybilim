from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from ..models.custom_user import CustomUser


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
        ("Ruxsatlar", {
            'fields': ('is_superuser', 'is_staff', 'is_active',),
            'classes': ('wide',),
        }),
        ("Foydalanuvchi Ruxsatlari and Guruhlari", {
            'fields': ('groups', 'user_permissions',),
            'classes': ('wide',),
        }),
    )
    add_fieldsets = (
        ('Admin yaratish', {
            'fields': ('email',),
            'classes': ('wide',),
        }),
        ('Parollar', {
            'fields': ('password1', 'password2',),
            'classes': ('wide',),
        }),
        ("Ruxsatlar", {
            'fields': ('is_superuser', 'is_staff', 'is_active',),
            'classes': ('wide',),
        }),
        ("Foydalanuvchi Ruxsatlari and Guruhlari", {
            'fields': ('groups', 'user_permissions',),
            'classes': ('wide',),
        }),
    )
