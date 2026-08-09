from django.urls import path

from ..views.change_profile import (
    ChangeProfileView,
)


urlpatterns = [
    path('my-profile/settings/change-profile/', ChangeProfileView.as_view(), name='change_profile'),
]
