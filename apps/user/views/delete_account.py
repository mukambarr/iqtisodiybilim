from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views import View


class DeleteAccountView(LoginRequiredMixin, View):
    login_url = reverse_lazy("user:login")

    def get(self, request):
        # render confirmation page
        return render(request, 'pages/confirm_delete.html')

    def post(self, request):
        user = request.user
        logout(request)
        user.delete()
        messages.success(
            request, "Sizning hisobingiz muvaffaqiyatli o'chirildi")
        return redirect('article:home')
