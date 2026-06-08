from django.contrib.sites.shortcuts import get_current_site

from django.template.loader import render_to_string

from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes

from django.contrib.auth.tokens import default_token_generator

from django.core.signing import TimestampSigner

from apps.common.utils.async_send_email import async_send_email


signer = TimestampSigner()


def send_change_email_verification_link(request, user, new_email):
    current_site = get_current_site(request)

    signed_email = signer.sign(new_email)

    html_message = render_to_string('emails/change_email_verify.html', {
        'user': user,
        "new_email": new_email,
        "email": signed_email,
        'domain': current_site.domain,
        'uid': urlsafe_base64_encode(force_bytes(user.pk)),
        'token': default_token_generator.make_token(user),
        'name': user.profile.full_name or new_email,
    })

    async_send_email(
        subject="Yangi email manzilingizni tasdiqlash",
        message="Yangi emailingizni tasdiqlash uchun yuborilgan xabar",
        to_email=new_email,
        html_message=html_message,
    )
