from django.urls import path

from ..views.change_profile import (
    ChangeProfileView,
)

from ..views.change_email import (
    ChangeEmailView,
)

from ..views.change_password import (
    ChangePasswordView,
)

from ..views.confirm_change_email import ConfirmEmailChangeView
from ..views.change_email_sent import ChangeEmailSentView


urlpatterns = [
    path('change-profile/', ChangeProfileView.as_view(), name='change-profile'),
    path('change-email/', ChangeEmailView.as_view(), name='change-email'),
    path('change-password/', ChangePasswordView.as_view(), name='change-password'),
    path(
        "email-change-confirm/<uidb64>/<token>/",
        ConfirmEmailChangeView.as_view(),
        name="email-change-confirm"
    ),
    path(
        "change-email/sent/",
        ChangeEmailSentView.as_view(),
        name="change-email-sent"
    ),
]
