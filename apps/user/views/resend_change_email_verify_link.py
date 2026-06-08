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
            messages.error(
                request,
                "Tasdiqlash jarayoni topilmadi. Iltimos, qaytadan urinib ko'ring")
            return redirect("user:change-email")

        last_sent = request.session.get("email_last_sent", 0)

        if time.time() - last_sent < self.COOLDOWN:
            messages.error(
                request,
                "Xavfsizlik sababli qayta yuborish vaqtincha cheklangan. Iltimos, 60 soniya kuting")
            return redirect("user:change-email-sent")

        send_change_email_verification_link(
            request=request,
            user=request.user,
            new_email=new_email
        )

        request.session["email_last_sent"] = time.time()

        messages.success(request, "Yangi tasdiqlash havolasi emailingizga yuborildi")

        return redirect("user:change-email-sent")
