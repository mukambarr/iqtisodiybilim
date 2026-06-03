from django.core.mail import send_mail
from django.conf import settings

from .run_in_background import run_in_background


@run_in_background(name_prefix="brevo_email_sender")
def async_send_email(subject, message, to_email, html_message=None):
    """
    Asynchronously send an email using Django's send_mail function.
    """

    recipient_list = (
        to_email if isinstance(to_email, (list, tuple)) else [to_email]
    )

    send_mail(
        subject=subject,
        message=message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=recipient_list,
        fail_silently=False,
        html_message=html_message,
    )
