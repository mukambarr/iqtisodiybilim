from django.contrib.sites.shortcuts import get_current_site

from django.template.loader import render_to_string

from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes

from django.contrib.auth.tokens import default_token_generator

from django.core.signing import TimestampSigner

from apps.common.utils.async_send_email import async_send_email


signer = TimestampSigner()


def send_change_email_verification_link(request, user, new_email):
    """
    Send a change email verification link to the user.

    Args:
        request: The request object.
        user: The user object.
        new_email: The new email address.

    Returns:
        True if the link is sent successfully, False otherwise.

    Example:
        >>> send_change_email_verification_link(request, user, new_email)

        True if the link is sent successfully, False otherwise.
    """

    current_site = get_current_site(request)

    signed_email = signer.sign(new_email)

    html_message = render_to_string('emails/change_email_verify.html', {
        'user': user,
        "email": signed_email,
        'domain': current_site.domain,
        'uid': urlsafe_base64_encode(force_bytes(user.pk)),
        'token': default_token_generator.make_token(user),
    })

    async_send_email(
        subject="Yangi email manzilingizni tasdiqlash",
        message="Yangi emailingizni tasdiqlash uchun yuborilgan xabar",
        to_email=new_email,
        html_message=html_message,
    )
