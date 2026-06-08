import logging

from django.contrib.auth import get_user_model
from django.contrib.auth.forms import PasswordResetForm

from django.core.mail import EmailMultiAlternatives

from django.template import loader

from apps.common.utils.run_in_background import run_in_background


logger = logging.getLogger(__name__)


UserModel = get_user_model()


class CustomPasswordResetForm(PasswordResetForm):

    @run_in_background
    def send_mail(
        self,
        subject_template_name,
        email_template_name,
        context,
        from_email,
        to_email,
        html_email_template_name=None,
    ):
        """
        Send a django.core.mail.EmailMultiAlternatives to `to_email`.
        """
        try:
            subject = loader.render_to_string(subject_template_name, context)
            subject = "".join(subject.splitlines())

            body = loader.render_to_string(email_template_name, context)

            email_message = EmailMultiAlternatives(
                subject, body, from_email, [to_email]
            )

            if html_email_template_name is not None:
                html_email = loader.render_to_string(
                    html_email_template_name, context
                )
                email_message.attach_alternative(html_email, "text/html")

            email_message.send(fail_silently=False)

        except Exception:
            logger.exception(
                "Failed to send password reset email to user_id=%s",
                context.get("user_id"),
            )

    def save(
        self,
        domain_override=None,
        subject_template_name="registration/password_reset_subject.txt",
        email_template_name="registration/password_reset_email.html",
        use_https=False,
        token_generator=None,
        from_email=None,
        request=None,
        html_email_template_name=None,
        extra_email_context=None,
    ):
        """
        Override and add user_id to context for logging purposes. This allows us to log the user_id in case of email sending failures, which can be crucial for debugging and support.
        """
        from django.contrib.auth.tokens import default_token_generator
        from django.contrib.sites.shortcuts import get_current_site
        from django.utils.encoding import force_bytes
        from django.utils.http import urlsafe_base64_encode

        if token_generator is None:
            token_generator = default_token_generator

        email = self.cleaned_data["email"]

        if not domain_override:
            current_site = get_current_site(request)
            site_name = current_site.name
            domain = current_site.domain
        else:
            site_name = domain = domain_override

        email_field_name = UserModel.get_email_field_name()

        for user in self.get_users(email):
            user_email = getattr(user, email_field_name)

            context = {
                "email": user_email,
                "domain": domain,
                "site_name": site_name,
                "uid": urlsafe_base64_encode(force_bytes(user.pk)),
                "user": user,  # 🔥 user object for email templates
                "user_id": user.pk,  # 🔥 user_id for logging purposes
                "token": token_generator.make_token(user),
                "protocol": "https" if use_https else "http",
                **(extra_email_context or {}),
            }

            self.send_mail(
                subject_template_name,
                email_template_name,
                context,
                from_email,
                user_email,
                html_email_template_name=html_email_template_name,
            )
