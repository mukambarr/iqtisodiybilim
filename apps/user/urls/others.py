from django.urls import path

from ..views.profile import (
    ProfileView,
)

from ..views.delete_account import (
    DeleteAccountView,
)


urlpatterns = [
    path('my-profile/', ProfileView.as_view(), name='my-profile'),
    path('delete-account/', DeleteAccountView.as_view(), name='delete-account'),
]
