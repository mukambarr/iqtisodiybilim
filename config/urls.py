from django.contrib import admin
from django.urls import path, include

from django.contrib.auth import views as auth_views

from .views import (
    CustomPasswordResetView,
    CustomPasswordResetConfirmView,

    PasswordResetResendView,
)

urlpatterns = [
    path('admin-panel/', admin.site.urls),

    path('', include('apps.user.urls')),
    path('', include('apps.category.urls')),
    path('', include('apps.contact.urls')),
    path('', include('apps.article.urls')),

    path('password-reset/', CustomPasswordResetView.as_view(), name='password_reset'),
    path('reset/<uidb64>/<token>/', CustomPasswordResetConfirmView.as_view(), name='password_reset_confirm'),

    path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(), name='password_reset_done'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(), name='password_reset_complete'),

    path('password-reset/resend/', PasswordResetResendView.as_view(), name='password_reset_resend'),
]

handler404 = 'config.errors.page_not_found_view'
