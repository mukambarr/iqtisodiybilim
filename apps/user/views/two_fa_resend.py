import time
import hashlib

from django.contrib import messages
from django.contrib.auth import get_user_model
from django.shortcuts import redirect
from django.views import View

from ..models.two_fa import TwoFACode
from ..utils.generate_code import generate_6_digit_code
from apps.common.utils.async_send_email import async_send_email


User = get_user_model()


class TwoFAResendView(View):

    def dispatch(self, request, *args, **kwargs):
        if not request.session.get('pre_2fa_user_id'):
            return redirect('user:login')
        return super().dispatch(request, *args, **kwargs)

    def get(self, request):
        last_sent = request.session.get('last_2fa_sent', 0)

        if time.time() - last_sent < 60:
            messages.error(request, "Iltimos, 60 soniya kutib, qayta urinib ko'ring.")
            return redirect('user:login-verify')

        user_id = request.session.get('pre_2fa_user_id')

        user = User.objects.filter(id=user_id).first()

        if not user:
            messages.error(request, "Foydalanuvchi topilmadi. Qaytadan kiring.")
            return redirect('user:login')

        TwoFACode.objects.filter(user=user).delete()

        code = generate_6_digit_code()

        hashed_code = hashlib.sha256(code.encode()).hexdigest()

        TwoFACode.objects.create(user=user, code=hashed_code)

        async_send_email(
            subject="Yangi tasdiqlash kodi",
            message=f"""
            Assalomu alaykum,

            Yangi tasdiqlash kodingiz:

            {code}

            Kod 5 daqiqa davomida amal qiladi.
            """.strip(),
            to_email=user.email,
        )

        request.session['last_2fa_sent'] = time.time()

        messages.success(request, "Yangi kod emailingizga yuborildi.")

        return redirect('user:login-verify')
