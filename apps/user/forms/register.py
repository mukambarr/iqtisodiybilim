from django import forms
from django.contrib.auth import get_user_model


User = get_user_model()


class RegisterForm(forms.ModelForm):
    password = forms.CharField(
        label="Parol",
        error_messages={
            "required": "Parolni kiriting",
        },
        widget=forms.PasswordInput(attrs={
            "class": "form-control border-end-0",
            "placeholder": "Kamida 6 belgi",
            "style": "border-radius:8px 0 0 8px; padding:10px 14px; font-size:14px",
        }),
    )

    class Meta:
        model = User
        fields = ["email"]

        labels = {
            "email": "Email",
        }

        error_messages = {
            "email": {
                "required": "Emailni kiriting.",
                "invalid": "To'g'ri email manzilini kiriting",
            },
        }

        widgets = {
            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "sizningemail@email.com",
                "style": "border-radius:8px; padding:10px 14px; font-size:14px",
            }),
        }

    def clean_email(self):
        email = self.cleaned_data["email"].strip()
        email = User.objects.normalize_email(email)

        if User.objects.filter(email=email).exists():
            raise forms.ValidationError(
                "Bu email allaqachon ro'yhatdan o'tgan"
            )

        return email

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get("password")

        if not password:
            return cleaned_data

        if len(password) < 6:
            self.add_error(
                "password",
                "Parol kamida 6 belgidan iborat bo'lishi kerak",
            )

        return cleaned_data

    def save(self):
        return User.objects.create_user(
            email=self.cleaned_data["email"],
            password=self.cleaned_data["password"],
        )
