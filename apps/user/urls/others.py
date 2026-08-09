from django.urls import path

from ..views.profile import (
    ProfileView,
)

from ..views.delete_account import (
    DeleteAccountView,
)


urlpatterns = [
    path('accounts/my-profile/', ProfileView.as_view(), name='my_profile'),
    path('my-profile/settings/delete-account/', DeleteAccountView.as_view(), name='delete_account'),
]
