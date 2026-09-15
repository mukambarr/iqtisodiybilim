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
    path('profile/', ProfileView.as_view(), name='my_profile'),
    path('profile/settings/delete/', DeleteAccountView.as_view(), name='delete_account'),
    path('profile/edit/', EditProfileView.as_view(), name='edit_profile'),
]
