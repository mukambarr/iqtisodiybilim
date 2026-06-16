from django.contrib.sites.shortcuts import get_current_site

from django.template.loader import render_to_string

from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes

from django.contrib.auth.tokens import default_token_generator

from apps.common.utils.async_send_email import async_send_email


def send_verification_link(request, user):
    """
    Send a verification link to the user.

    Args:
        request: The request object.
        user: The user object.

    Returns:
        True if the link is sent successfully, False otherwise.

    Example:
        >>> send_verification_link(request, user)
        True if the link is sent successfully, False otherwise.
    """

    current_site = get_current_site(request)

    html_message = render_to_string('emails/verify_email.html', {
        'user': user,
        'domain': current_site.domain,
        'uid': urlsafe_base64_encode(force_bytes(user.pk)),
        'token': default_token_generator.make_token(user),
    })

    async_send_email(
        subject="Akkauntingizni tasdiqlash",
        message="Emailingizni tasdiqlash uchun yuborilgan xabar",
        to_email=user.email,
        html_message=html_message,
    )
