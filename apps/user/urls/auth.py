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
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/login/', LoginView.as_view(), name='login'),
    path('auth/logout/', CustomLogoutView.as_view(), name='logout'),
]
