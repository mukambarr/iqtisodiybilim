from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views import View
from django.contrib.sessions.models import Session
from django.utils import timezone


def delete_user_sessions(user):
    sessions = Session.objects.filter(expire_date__gte=timezone.now())

    for session in sessions:
        data = session.get_decoded()
        if data.get('_auth_user_id') == str(user.id):
            session.delete()


class DeleteAccountView(LoginRequiredMixin, View):
    login_url = reverse_lazy("user:login")
    success_url = reverse_lazy("article:home")

    def post(self, request):
        user = request.user

        delete_user_sessions(user)

        logout(request)

        user.delete()

        messages.success(
            request, "Sizning akkauntingiz muvaffaqiyatli o'chirildi")
        return redirect(self.success_url)
