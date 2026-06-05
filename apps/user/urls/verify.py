from django.urls import path

from ..views.verify_email import VerifyEmailView, VerifyEmailSentView


urlpatterns = [
    path(
        'verify-email-sent/',
        VerifyEmailSentView.as_view(),
        name='verify-email-sent'),
    path(
        'verify-email/<uidb64>/<token>/',
        VerifyEmailView.as_view(),
        name='verify-email'),
]
