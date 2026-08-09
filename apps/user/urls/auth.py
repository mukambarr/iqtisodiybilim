from django.urls import path

from ..views.register import (
    RegisterView,
)

from ..views.login import (
    LoginView,
)

from ..views.logout import (
    CustomLogoutView,
)


urlpatterns = [
    path('accounts/register/', RegisterView.as_view(), name='register'),
    path('accounts/login/', LoginView.as_view(), name='login'),
    path('my-profile/settings/logout/', CustomLogoutView.as_view(), name='logout'),
]
