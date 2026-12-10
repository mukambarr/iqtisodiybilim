from django import forms
from django.contrib.auth import get_user_model
<<<<<<< HEAD
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
=======
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c


User = get_user_model()


class RegisterForm(forms.ModelForm):
    password = forms.CharField(
        label="Parol",
        error_messages={
            "required": "Parolni kiriting",
        },
        widget=forms.PasswordInput(attrs={
            "class": "input-field",
<<<<<<< HEAD
            "placeholder": "Kamida 8 belgi",
=======
            "placeholder": "Kamida 6 belgi",
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
            "autocomplete": "new-password",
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
                "class": "input-field",
                "placeholder": "sizningemail@email.com",
                "autocomplete": "email",
            }),
        }

    def clean_email(self):
        email = self.cleaned_data["email"].strip()
<<<<<<< HEAD
        email = email.casefold()
=======
        email = User.objects.normalize_email(email)
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c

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

<<<<<<< HEAD
        try:
            validate_password(password, self.instance)
        except ValidationError as error:
            self.add_error("password", error)
=======
        if len(password) < 6:
            self.add_error(
                "password",
                "Parol kamida 6 belgidan iborat bo'lishi kerak",
            )
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c

        return cleaned_data

    def save(self):
        return User.objects.create_user(
            email=self.cleaned_data["email"],
            password=self.cleaned_data["password"],
        )
