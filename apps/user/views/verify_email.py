from django.views import View
from django.contrib.auth import get_user_model, login
from django.contrib import messages
from django.shortcuts import redirect, render
from django.utils.http import urlsafe_base64_decode
from django.utils.encoding import force_str
from django.contrib.auth.tokens import default_token_generator

from apps.common.utils.async_send_email import async_send_email


User = get_user_model()


class VerifyEmailView(View):
    def get(self, request, uidb64, token):
        try:
            uid = force_str(urlsafe_base64_decode(uidb64))
            user = User.objects.get(pk=uid)
        except (TypeError, ValueError, OverflowError, User.DoesNotExist):
            user = None

        if user is not None and default_token_generator.check_token(user, token):
            user.is_active = True
            user.save()
            async_send_email(
                subject="Akkauntingiz muvaffaqiyatli faollashtirildi",
                message=f"""
                Assalomu alaykum {user.email},

                Sizning akkauntingiz muvaffaqiyatli faollashtirildi.

                Endi siz tizimdan to'liq foydalanishingiz mumkin.

                Agar bu amalni siz bajarmagan bo'lsangiz, darhol parolingizni o'zgartiring.

                — Iqtisodiybilim jamoasi
                """.strip(),
                to_email=user.email,
            )
            request.session.pop('pending_verify_user_id', None)
            request.session.pop('verify_email', None)
            request.session.pop('verify_time', None)
            login(request, user)
            messages.success(
                request, "Akkauntingiz muvaffaqiyatli faollashtirildi. Xush kelibsiz!")
            return redirect('user:my-profile')
        else:
            messages.error(
                request,
                "Tasdiqlash havolasi eskirgan. Iltimos, qaytadan urinib ko'ring")
            return redirect('user:login')


class VerifyEmailSentView(View):
    template_name = 'emails/verify_email_sent.html'

    def get(self, request):
        user_id = request.session.get('pending_verify_user_id', None)
        user = None

        if user_id:
            try:
                user = User.objects.get(pk=user_id)
            except User.DoesNotExist:
                pass

        return render(request, self.template_name, context={'user': user})
