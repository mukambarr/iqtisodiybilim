import hashlib

from django.contrib import messages
from django.contrib.auth import login, get_user_model
from django.shortcuts import redirect, render
from django.views import View

from ..models.two_fa import TwoFACode
from ..forms.two_fa import TwoFAVerifyForm


User = get_user_model()


class TwoFAVerifyView(View):
    template_name = "two_fa/two_fa_verify.html"

    def dispatch(self, request, *args, **kwargs):
        if not request.session.get('pre_2fa_user_id'):
            return redirect('user:login')
        return super().dispatch(request, *args, **kwargs)

    def get(self, request):
        form = TwoFAVerifyForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = TwoFAVerifyForm(request.POST)

        if not form.is_valid():
            return render(request, self.template_name, {'form': form})

        user_id = request.session.get('pre_2fa_user_id')
        remember_me = request.session.get('pre_2fa_remember_me', False)

        user = User.objects.filter(id=user_id).first()

        if not user:
            messages.error(request, "Foydalanuvchi topilmadi. Qaytadan kiring.")
            return redirect('user:login')

        two_fa_code = TwoFACode.objects.filter(user=user, is_used=False).first()

        if not two_fa_code:
            messages.error(request, "Kod topilmadi. Qaytadan kiring.")
            return redirect('user:login')

        if two_fa_code.is_expired():
            two_fa_code.delete()
            messages.error(request, "Kod muddati tugagan. Qaytadan kiring.")
            return redirect('user:login')

        if two_fa_code.attempts >= 3:
            two_fa_code.delete()
            messages.error(request, "Urinishlar soni tugadi. Qaytadan kiring.")
            return redirect('user:login')

        entered_code = form.cleaned_data['code']
        hashed_entered = hashlib.sha256(entered_code.encode()).hexdigest()

        if hashed_entered == two_fa_code.code:
            two_fa_code.is_used = True
            two_fa_code.save()
            two_fa_code.delete()

            login(request, user)

            if remember_me:
                request.session.set_expiry(1209600)
            else:
                request.session.set_expiry(0)

            request.session.pop('pre_2fa_user_id', None)
            request.session.pop('pre_2fa_remember_me', None)

            messages.success(
                request, "Xush kelibsiz! Siz muvaffaqiyatli tizimga kirdingiz.")
            return redirect('user:my-profile')

        else:
            two_fa_code.attempts += 1
            two_fa_code.save()

            qolgan = 3 - two_fa_code.attempts

            messages.error(request, f"Kod noto'g'ri. {qolgan} ta urinish qoldi.")
            return render(request, self.template_name, {'form': form})
