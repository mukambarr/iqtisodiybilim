from django.urls import path

from ..views.two_fa_toggle import ToggleTwoFactorAuth


urlpatterns = [
    path(
        'settings/2fa/toggle/',
        ToggleTwoFactorAuth.as_view(),
        name='two-fa-toggle',
    ),
]
