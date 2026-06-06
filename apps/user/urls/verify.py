from django.urls import path

from ..views.verify_email import VerifyEmailView, VerifyEmailSentView
from ..views.resend_verify_email import ResendVerifyEmailView


urlpatterns = [
    path(
        'verify-email-sent/',
        VerifyEmailSentView.as_view(),
        name='verify-email-sent'),
    path(
        'verify-email/<uidb64>/<token>/',
        VerifyEmailView.as_view(),
        name='verify-email'),
    path('verify-email/resend/',
         ResendVerifyEmailView.as_view(),
         name='verify_email_resend'),
]
