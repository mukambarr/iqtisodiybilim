from django import forms

from django.contrib.auth import get_user_model


User = get_user_model()


class RegisterForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control border-end-0',
            'placeholder': 'Kuchli parol yarating',
            'id': 'id_password',
            'style': 'border-radius:8px 0 0 8px; padding:10px 14px; font-size:14px',
        })
    )
    repeat_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control border-end-0',
            'placeholder': 'Parolni qayta kiriting',
            'id': 'id_repeat_password',
            'style': 'border-radius:8px 0 0 8px; padding:10px 14px; font-size:14px',
        })
    )

    class Meta:
        model = User
        fields = ['email']

        widgets = {
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'example@email.com',
                'id': 'id_email',
                'style': 'border-radius:8px; padding:10px 14px; font-size:14px',
                'required': True,
            }),
        }

    def clean_email(self):
        email = self.cleaned_data.get('email').strip().lower()

        if User.objects.filter(email=email,
                               is_active=True).exists():
            raise forms.ValidationError(
                "Bu email allaqachon ro'yxatdan o'tgan. Iltimos, boshqa email kiriting")

        return email

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get('password')
        repeat_password = cleaned_data.get('repeat_password')
        email = cleaned_data.get('email')

        if password and email and password == email:
            self.add_error(
                'password',
                "Parol email bilan bir xil bo'lishi mumkin emas. Boshqa parol tanlang")

        if password and len(password) < 8:
            self.add_error(
                'password',
                "Parol kamida 8 ta belgidan iborat bo'lishi kerak. Kuchliroq parol tanlang")

        if password != repeat_password:
            self.add_error(
                'repeat_password',
                "Parollar mos kelmadi. Iltimos, yana bir bor tekshiring")

        return cleaned_data
