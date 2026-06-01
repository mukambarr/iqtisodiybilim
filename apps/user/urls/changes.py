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


urlpatterns = [
    path('change-profile/', ChangeProfileView.as_view(), name='change-profile'),
    path('change-email/', ChangeEmailView.as_view(), name='change-email'),
    path('change-password/', ChangePasswordView.as_view(), name='change-password'),
]
