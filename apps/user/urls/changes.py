from django.urls import path

from ..views.change_profile import (
    ChangeProfileView,
)


urlpatterns = [
    path('change-profile/', ChangeProfileView.as_view(), name='change-profile'),
]
