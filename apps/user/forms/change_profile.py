from django import forms
from ..models.profile import Profile


class ChangeProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["first_name", "last_name", "bio", "profile_image"]

        labels = {
            "first_name": "Ism",
            "last_name": "Familiya",
            "bio": "Bio",
            "profile_image": ""
        }

        help_texts = {
            "bio": "O'zingiz haqida qisqacha ma'lumot (maks. 300 belgi)"
        }

        widgets = {
            "first_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "ismingiz"
            }),
            "last_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "familiyangiz"
            }),
            "bio": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "o'zingiz haqingizda yozing...",
                "rows": 5
            }),
            "profile_image": forms.ClearableFileInput(attrs={
                "class": "form-control"
            }),
        }
