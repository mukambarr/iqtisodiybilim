from django import forms


class ChangePasswordForm(forms.Form):
    current_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "id": "current_password",
            "placeholder": "Hozirgi parolingiz"
        })
    )

    new_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "id": "new_password",
            "placeholder": "Yangi kuchli parol"
        })
    )

    repeat_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "id": "repeat_password",
            "placeholder": "Yangi parolni qayta kiriting"
        })
    )

    def __init__(self, user=None, *args, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned = super().clean()

        current = cleaned.get("current_password")
        new = cleaned.get("new_password")
        repeat = cleaned.get("repeat_password")

        if self.user and not self.user.check_password(current):
            self.add_error(
                "current_password",
                "Joriy parol noto'g'ri. Iltimos, qayta tekshirib kiriting")

        if new and repeat and new != repeat:
            self.add_error(
                "repeat_password",
                "Yangi parollar mos kelmadi. Iltimos, yana bir bor tekshiring")

        if new and len(new) < 8:
            self.add_error(
                "new_password",
                "Parol kamida 8 ta belgidan iborat bo'lishi kerak. Kuchliroq parol tanlang")

        return cleaned
