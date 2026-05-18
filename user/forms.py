from django import forms

from django.contrib.auth import authenticate

from django.contrib.auth import get_user_model


User = get_user_model()


class ChangeProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'bio', 'profile_image']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({
                "class": "form-control"
            })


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

    remember_me = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(attrs={
            'class': 'form-check-input',
            'id': 'id_remember_me',
        })
    )

    class Meta:
        model = User
        fields = [
            'first_name',
            'last_name',
            'email',
            'bio',
            'profile_image',
        ]

        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ismingiz',
                'id': 'id_first_name',
                'style': 'border-radius:8px; padding:10px 14px; font-size:14px',
                'required': True,
            }),

            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Familiyangiz',
                'id': 'id_last_name',
                'style': 'border-radius:8px; padding:10px 14px; font-size:14px',
                'required': True,
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'example@email.com',
                'id': 'id_email',
                'style': 'border-radius:8px; padding:10px 14px; font-size:14px',
                'required': True,
            }),

            'bio': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': "O'zingiz haqida qisqacha yozing...",
                'id': 'id_bio',
                'rows': 3,
                'style': 'border-radius:8px; padding:10px 14px; font-size:14px; resize:none',
            }),

            'profile_image': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'id': 'id_profile_image',
                'accept': 'image/*',
                'style': 'border-radius:8px; font-size:14px',
            }),
        }

    def clean_email(self):
        email = self.cleaned_data.get('email').strip().lower()

        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Bu email allaqachon mavjud")

        return email

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get('password')
        repeat_password = cleaned_data.get('repeat_password')
        email = cleaned_data.get('email')

        if password and email and password == email:
            self.add_error(
                'password', "Parol email bilan bir xil bo'lmasligi kerak")

        if password and len(password) < 8:
            self.add_error(
                'password', "Parol kamida 8 ta belgidan iborat bo'lishi kerak")

        if password != repeat_password:
            self.add_error('repeat_password', "Parollar mos kelmadi")

        return cleaned_data


class LoginForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            "class": "form-control",
            "placeholder": "example@email.com"
        })
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Parolingizni kiriting"
        })
    )

    remember_me = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(attrs={
            "class": "form-check-input"
        })
    )

    def __init__(self, request=None, *args, **kwargs):
        self.request = request
        self.user = None
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get("email")
        password = cleaned_data.get("password")

        if email and password:
            self.user = authenticate(
                self.request,
                email=email.lower(),
                password=password
            )

            if not self.user:
                raise forms.ValidationError(
                    "Email yoki parol noto'g'ri"
                )

        return cleaned_data

    def get_user(self):
        return self.user


class ChangeEmailForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            "class": "form-control",
            "placeholder": "example@yangiemail.com"
        })
    )

    def __init__(self, user=None, *args, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()

        if self.user and email == self.user.email:
            raise forms.ValidationError(
                "Bu allaqachon sizning joriy emailingiz")

        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Bu email allaqachon ishlatilmoqda")

        return email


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
            self.add_error("current_password", "Joriy parol noto'g'ri")

        if new and repeat and new != repeat:
            self.add_error("repeat_password", "Parollar mos emas")

        if new and len(new) < 8:
            self.add_error("new_password", "Parol kamida 8 ta belgidan iborat")

        return cleaned
