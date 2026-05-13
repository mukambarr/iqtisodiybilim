from django.db import IntegrityError

from django.shortcuts import render, redirect

from django.views import View

from django.contrib.auth import login, logout, authenticate
from django.contrib.auth import update_session_auth_hash

from django.contrib.auth.mixins import LoginRequiredMixin

from django.contrib import messages

from django.contrib.auth import get_user_model

from .forms import ChangeProfileForm


User = get_user_model()


class RegisterView(View):
    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            messages.info(request, "Siz allaqachon tizimga kirgansiz!")
            return redirect('dashboard')
        return super().dispatch(request, *args, **kwargs)

    def get(self, request):
        return render(request, 'register.html')

    def post(self, request):
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        bio = request.POST.get('bio')
        profile_image = request.FILES.get('profile_image')
        email = request.POST.get('email').strip().lower()
        password = request.POST.get('password')
        repeat_password = request.POST.get('repeat_password')

        remember_me = request.POST.get('remember_me') == 'on'

        if not all([email, password, repeat_password]):
            messages.error(request, "Barcha kerakli maydonlarni to'ldiring")
            return redirect('register')
        
        if password == email:
            messages.error(request, "Parol elektron pochta manzilidan farq qilishi kerak")
            return redirect('register')

        if password != repeat_password:
            messages.error(request, "Parollar mos kelmaydi")
            return redirect('register')

        if len(password) < 8:
            messages.error(request, "Parol kamida 8 ta belgidan iborat bo'lishi kerak")
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Ushbu e-pochta manzili allaqachon ro'yxatdan o'tkazilgan")
            return redirect('register')
        
        user = User.objects.create_user(
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
            bio=bio,
            profile_image=profile_image
        )

        login(request, user)

        if remember_me:
            request.session.set_expiry(1209600)
        else:
            request.session.set_expiry(604800)

        messages.success(request, "Ro'yxatdan o'tish va tizimga kirish muvaffaqiyatli! qaytib kelganingizdan xursandmiz")
        return redirect('dashboard')


class LoginView(View):
    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            messages.info(request, "Siz allaqachon tizimga kirgansiz!")
            return redirect('dashboard')
        return super().dispatch(request, *args, **kwargs)
    
    def get(self, request):
        return render(request, 'login.html')
    
    def post(self, request):
        email = request.POST.get('email').strip().lower()
        password = request.POST.get('password')

        remember_me = request.POST.get('remember_me') == 'on'

        user = authenticate(request, email=email, password=password)

        if user is not None:
            login(request, user)

            if remember_me:
                request.session.set_expiry(1209600)
            else:
                request.session.set_expiry(604800)

            messages.success(request, "Kirish muvaffaqiyatli! qaytib kelganingizdan xursandmiz")
            return redirect('dashboard')
        else:
            messages.error(request, "Yaroqsiz elektron pochta yoki parol. Iltimos, qayta urinib ko'ring")
            return redirect('login')


class ProfileView(LoginRequiredMixin, View):
    login_url = 'login'

    def get(self, request):
        return render(request, 'dashboard.html')


class LogoutView(LoginRequiredMixin, View):
    login_url = 'login'

    def get(self, request):
        logout(request)
        messages.success(request, "Siz tizimdan muvaffaqiyatli chiqdingiz")
        return redirect('home')


class DeleteAccountView(LoginRequiredMixin, View):
    login_url = 'login'

    def get(self, request):
        user = request.user
        logout(request)
        user.delete()
        messages.success(request, "Hisobingiz o'chirildi")
        return redirect('home')


class ChangeProfileView(LoginRequiredMixin, View):
    login_url = 'login'

    def get(self, request):
        form = ChangeProfileForm(instance=request.user)
        return render(request, 'change_profile.html', {'form': form})

    def post(self, request):
        form = ChangeProfileForm(
            request.POST,
            request.FILES,
            instance=request.user
        )

        if form.is_valid():
            form.save()
            messages.success(request, "Profil muvaffaqiyatli yangilandi")
            return redirect('dashboard')

        messages.error(request, "Quyidagi xatolarni tuzating")
        return render(request, 'change_profile.html', {'form': form})


class ChangeEmailView(LoginRequiredMixin, View):
    login_url = 'login'

    def get(self, request):
        return render(request, 'change_email.html')

    def post(self, request):
        new_email = request.POST.get('email').strip().lower()

        if not new_email:
            messages.error(request, "Iltimos, to'g'ri e-pochta manzilini kiriting")
            return redirect('change-email')

        if new_email == request.user.email:
            messages.info(request, "Bu allaqachon sizning joriy elektron pochta manzilingiz")
            return redirect('change-email')

        if User.objects.filter(email=new_email).exists():
            messages.error(request, "Bu email allaqachon ishlatilmoqda")
            return redirect('change-email')

        request.user.email = new_email

        try:
            request.user.save(update_fields=["email"])
        except IntegrityError:
            messages.error(request, "Bu email allaqachon ishlatilmoqda")

        messages.success(request, "Sizning elektron pochta manzilingiz muvaffaqiyatli yangilandi")
        return redirect('dashboard')


class ChangePasswordView(LoginRequiredMixin, View):
    login_url = 'login'

    def get(self, request):
        return render(request, 'change_password.html')

    def post(self, request):
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        repeat_password = request.POST.get('repeat_password')

        user = request.user

        if not user.check_password(current_password):
            messages.error(request, "Joriy parol noto'g'ri")
            return redirect('change-password')

        if new_password != repeat_password:
            messages.error(request, "Yangi parollar mos kelmaydi")
            return redirect('change-password')

        if len(new_password) < 8:
            messages.error(request, "Parol kamida 8 ta belgidan iborat bo'lishi kerak")
            return redirect('change-password')

        user.set_password(new_password)
        user.save()

        update_session_auth_hash(request, user)

        messages.success(request, "Parolingiz muvaffaqiyatli o'zgartirildi")
        return redirect('dashboard')
