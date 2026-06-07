import time

from django.contrib import messages
from django.shortcuts import redirect
from django.views import View

from ..utils.change_email_verification_link import send_change_email_verification_link


class ResendChangeEmailView(View):
    COOLDOWN = 60

    def get(self, request):
        new_email = request.session.get("new_email", None)

        if not new_email:
            messages.error(request, "Email topilmadi. Qaytadan urinib ko'ring.")
            return redirect("user:change-email")

        last_sent = request.session.get("email_last_sent", 0)

        if time.time() - last_sent < self.COOLDOWN:
            messages.error(request, "60 soniya kuting, qayta yuborish mumkin emas.")
            return redirect("user:change-email-sent")

        send_change_email_verification_link(
            request=request,
            user=request.user,
            new_email=new_email
        )

        request.session["email_last_sent"] = time.time()

        messages.success(request, "Tasdiqlash linki qayta yuborildi")

        return redirect("user:change-email-sent")
