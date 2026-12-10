from django import forms
from ..models.profile import Profile


class EditProfileForm(forms.ModelForm):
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
<<<<<<< HEAD
                "rows": 5,
                "maxlength": 300,
=======
                "rows": 5
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
            }),
            "profile_image": forms.FileInput(attrs={
                "class": "visually-hidden",
                "id": "id_profile_image"
            }),
        }
<<<<<<< HEAD

    def clean_bio(self):
        bio = self.cleaned_data.get("bio", "")
        if len(bio) > 300:
            raise forms.ValidationError("Bio 300 belgidan oshmasligi kerak.")
        return bio
=======
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
