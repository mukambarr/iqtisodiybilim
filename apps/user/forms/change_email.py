from django import forms

from django.contrib.auth import get_user_model


User = get_user_model()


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
                "Bu sizning hozirgi emailingiz. Iltimos, boshqa email kiriting")

        if User.objects.filter(email=email).exists():
            raise forms.ValidationError(
                "Bu email allaqachon ro'yxatdan o'tgan. Iltimos, boshqa email kiriting")

        return email
