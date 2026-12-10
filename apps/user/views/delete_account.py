from django.contrib import messages
<<<<<<< HEAD
from django.contrib.auth.mixins import LoginRequiredMixin
=======
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
from django.urls import reverse_lazy
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.views import View


<<<<<<< HEAD
class DeleteAccountView(LoginRequiredMixin, View):
    def post(self, request):
        user = request.user
        logout(request)
        user.delete()
=======
class DeleteAccountView(View):
    def post(self, request):
        logout(request)
        request.user.delete()
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
        messages.success(request, "Profilingiz o'chirildi")
        return redirect(reverse_lazy("home"))
