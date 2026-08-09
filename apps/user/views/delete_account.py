from django.contrib import messages
from django.urls import reverse_lazy
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.views import View


class DeleteAccountView(View):
    def post(self, request):
        logout(request)
        request.user.delete()
        messages.success(request, "Profilingiz o'chirildi")
        return redirect(reverse_lazy("home"))
