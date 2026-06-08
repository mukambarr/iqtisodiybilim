from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views import View
from django.contrib.sessions.models import Session
from django.utils import timezone

from apps.common.utils.async_send_email import async_send_email
from apps.common.utils.network import get_client_ip


def delete_user_sessions(user):
    sessions = Session.objects.filter(expire_date__gte=timezone.now())

    for session in sessions:
        data = session.get_decoded()
        if data.get('_auth_user_id') == str(user.id):
            session.delete()


class DeleteAccountView(LoginRequiredMixin, View):
    login_url = reverse_lazy("user:login")

    def get(self, request):
        # render confirmation page
        return render(request, 'pages/confirm_delete.html')

    def post(self, request):
        user = request.user

        ip = get_client_ip(request)
        user_agent = request.META.get("HTTP_USER_AGENT")

        async_send_email(
            subject="Akkaunt o'chirildi",
            message=f"""
            Assalomu alaykum,

            Sizning akkauntingiz o'chirildi.

            IP: {ip}
            Qurilma: {user_agent}
            Vaqt: {timezone.now().strftime('%Y-%m-%d %H:%M')}

            Agar bu amalni siz bajarmagan bo'lsangiz:
                - darhol support bilan bog'laning
                - imkon qadar tezroq murojaat qiling
            """.strip(),
            to_email=user.email,
        )

        delete_user_sessions(user)

        logout(request)

        user.delete()

        messages.success(
            request, "Sizning akkauntingiz muvaffaqiyatli o'chirildi")
        return redirect('article:home')
