from django.urls import path

from .views import (
    RegisterView,
    ProfileView,
    CustomLogoutView,
    LoginView,
    DeleteAccountView,
    ChangeProfileView,
    ChangeEmailView,
    ChangePasswordView
)

app_name = 'user'


urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),
    path('dashboard/', ProfileView.as_view(), name='dashboard'),

    path('delete-account/', DeleteAccountView.as_view(), name='delete-account'),

    path('change-profile/', ChangeProfileView.as_view(), name='change-profile'),
    path('change-email/', ChangeEmailView.as_view(), name='change-email'),
    path('change-password/', ChangePasswordView.as_view(), name='change-password'),
]
