from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from ..models.custom_user import CustomUser, CustomGroup
from django.contrib.auth.models import Group


admin.site.unregister(Group)


@admin.register(CustomGroup)
class CustomGroupAdmin(admin.ModelAdmin):
    search_fields = ("name",)
    ordering = ("name",)
    filter_horizontal = ("permissions",)
    
    def formfield_for_manytomany(self, db_field, request=None, **kwargs):
        if db_field.name == "permissions":
            qs = kwargs.get("queryset", db_field.remote_field.model.objects)
            kwargs["queryset"] = qs.select_related("content_type")
        return super().formfield_for_manytomany(db_field, request=request, **kwargs)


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
