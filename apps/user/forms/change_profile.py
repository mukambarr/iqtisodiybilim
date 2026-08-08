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
            "bio": "O'zingiz haqingizda qisqacha ma'lumot (maks. 300 belgi)"
        }

        widgets = {
            "first_name": forms.TextInput(attrs={
                "class": "input-field",
                "placeholder": "Ismingiz"
            }),
            "last_name": forms.TextInput(attrs={
                "class": "input-field",
                "placeholder": "Familiyangiz"
            }),
            "bio": forms.Textarea(attrs={
                "class": "input-field",
                "placeholder": "O'zingiz haqingizda yozing...",
                "rows": 5
            }),
            "profile_image": forms.FileInput(attrs={
                "class": "visually-hidden",
                "id": "id_profile_image"
            }),
        }
