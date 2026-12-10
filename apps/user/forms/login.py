from django import forms
from django.contrib.auth import authenticate


class LoginForm(forms.Form):
    email = forms.EmailField(
        label="Email",
        error_messages={
            "required": "Emailni kiriting",
            "invalid": "To'g'ri email manzilini kiriting",
        },
        widget=forms.EmailInput(attrs={
            "class": "input-field",
            "placeholder": "sizningemail@email.com",
            "autocomplete": "email",
        }),
    )

    password = forms.CharField(
        label="Parol",
        error_messages={
            "required": "Parolni kiriting",
        },
        widget=forms.PasswordInput(attrs={
            "class": "input-field",
            "placeholder": "Parolingizni kiriting",
            "autocomplete": "current-password",
        }),
    )

    def __init__(self, request=None, *args, **kwargs):
        self.request = request
        self.user = None
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()

        email = cleaned_data.get("email")
        password = cleaned_data.get("password")

        if not email or not password:
            return cleaned_data

<<<<<<< HEAD
        email = email.strip().casefold()
=======
        email = email.strip().lower()
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c

        self.user = authenticate(
            self.request,
            email=email,
            password=password,
        )

        if self.user is None:
            self.add_error(
                "password",
                "Email yoki parol noto'g'ri",
            )

        return cleaned_data

    def get_user(self):
        return self.user
