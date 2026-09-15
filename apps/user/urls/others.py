from django.urls import path

from ..views.profile import (
    ProfileView,
)

from ..views.delete_account import (
    DeleteAccountView,
)

from ..views.edit_profile import (
    EditProfileView,
)


urlpatterns = [
    path('accounts/my-profile/', ProfileView.as_view(), name='my_profile'),
    path('my-profile/settings/delete-account/', DeleteAccountView.as_view(), name='delete_account'),
    path('my-profile/settings/edit-profile/', EditProfileView.as_view(), name='edit_profile'),
]
