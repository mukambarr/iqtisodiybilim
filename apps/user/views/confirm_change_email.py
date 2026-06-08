from django.views import View
from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages

from django.utils.http import urlsafe_base64_decode
from django.utils.encoding import force_str

from django.contrib.auth import get_user_model, login
from django.contrib.auth.tokens import default_token_generator

from django.core.signing import TimestampSigner, BadSignature, SignatureExpired
from apps.common.utils.async_send_email import async_send_email


User = get_user_model()


class ConfirmEmailChangeView(View):
    def get(self, request, uidb64, token):
        signed_email = request.GET.get('email')

        if not signed_email:
            messages.error(request, "Tasdiqlash havolasi noto'g'ri yoki to'liq emas")
            return redirect("user:login")

        try:
            uid = force_str(urlsafe_base64_decode(uidb64))
            user = get_object_or_404(User, pk=uid)
        except Exception:
            messages.error(request, "Tasdiqlash havolasi yaroqsiz")
            return redirect("user:login")

        if not default_token_generator.check_token(user, token):
            messages.error(request, "Tasdiqlash havolasi muddati tugagan")
            return redirect("user:login")

        signer = TimestampSigner()

        try:
            new_email = signer.unsign(signed_email, max_age=3600)
        except SignatureExpired:
            messages.error(request, "Tasdiqlash ma'lumotlari noto'g'ri")
            return redirect("user:login")
        except BadSignature:
            messages.error(request, "Tasdiqlash ma'lumotlari noto'g'ri")
            return redirect("user:login")

        if User.objects.filter(email=new_email).exclude(pk=user.pk).exists():
            messages.error(
                request, "Bu email allaqachon boshqa akkauntda ishlatilmoqda")
            return redirect("user:login")

        async_send_email(
            subject="Sizning emailingiz o'zgartirildi",
            message="""
            Assalomu alaykum,

            Sizning akkauntingiz email manzili muvaffaqiyatli o'zgartirildi.

            Agar bu amalni siz bajarmagan bo'lsangiz:
            - darhol parolingizni o'zgartiring
            - support bilan bog'laning

            Bu xabar xavfsizlik maqsadida yuborildi.
            """.strip(),
            to_email=user.email,
        )

        user.email = new_email
        user.save()

        login(request=request, user=user)

        async_send_email(
            subject="Sizning emailingiz muvaffaqiyatli yangilandi",
            message="Endi ushbu email orqali tizimga kirishingiz mumkin",
            to_email=new_email,
        )

        request.session.pop('new_email', None)
        request.session.pop('email_last_sent', None)

        messages.success(request, "Email manzilingiz muvaffaqiyatli yangilandi")

        return redirect("user:my-profile")
