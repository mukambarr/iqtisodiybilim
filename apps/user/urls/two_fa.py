from django.urls import path

from ..views.two_fa_toggle import ToggleTwoFactorAuth
from ..views.two_fa_verify import TwoFAVerifyView
from ..views.two_fa_resend import TwoFAResendView


urlpatterns = [
    path(
        'settings/2fa/toggle/',
        ToggleTwoFactorAuth.as_view(),
        name='two-fa-toggle',
    ),
    path(
        'login/verify/',
        TwoFAVerifyView.as_view(),
        name='login-verify',
    ),
    path('login/resend/', TwoFAResendView.as_view(), name='login-resend'),
]
