import time

from django.views import View
from django.shortcuts import redirect
from django.contrib import messages
from django.contrib.auth import get_user_model

from ..utils.send_verification_link import send_verification_link


User = get_user_model()


class ResendVerifyEmailView(View):

    def get(self, request):
        last_time = request.session.get('verify_time', 0)

        if time.time() - last_time < 60:
            messages.error(request, "60 soniya kuting")
            return redirect('user:verify-email-sent')

        email = request.session.get('verify_email', None)

        if not email:
            messages.error(request, "Email topilmadi")
            return redirect('register')

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            messages.error(request, "Foydalanuvchi topilmadi")
            return redirect('register')

        if user.is_active:
            messages.info(request, "Email allaqachon tasdiqlangan")
            return redirect('login')

        send_verification_link(request=request, user=user)

        request.session['verify_time'] = time.time()

        messages.success(request, "Tasdiqlash emaili qayta yuborildi")

        return redirect('user:verify-email-sent')
