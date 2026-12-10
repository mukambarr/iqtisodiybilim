from django import forms
from ..models.contact import Contact


class ContactForm(forms.ModelForm):
<<<<<<< HEAD
    website = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            "tabindex": "-1",
            "autocomplete": "off",
            "aria-hidden": "true",
            "style": "position:absolute;left:-10000px;",
        }),
    )

=======
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
    class Meta:
        model = Contact
        fields = [
            'full_name',
            'email',
            'telegram_username',
            'message',
        ]

        error_messages = {
            "full_name": {
                "required": "Ism-familiyangizni kiriting",
            },
            "email": {
                "required": "Emailni kiriting",
                "invalid": "To'g'ri email manzilini kiriting",
            },
            "message": {
                "required": "Xabar yozing",
            },
        }

        labels = {
            "full_name": "Ism-familiya",
            "email": "Email",
            "telegram_username": "Telegram",
            "message": "Xabar",
        }

        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'input-field',
                'placeholder': 'Ismingiz va familiyangiz...'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'input-field',
                'placeholder': 'sizningemail@email.com'
            }),
            'telegram_username': forms.TextInput(attrs={
                'class': 'input-field',
                'placeholder': 'Telegram username...'
            }),
            'message': forms.Textarea(attrs={
                'class': 'input-field',
                'rows': 6,
                'placeholder': 'Fikringiz yoki savolingizni yozing...'
            }),
        }
<<<<<<< HEAD

    def clean_website(self):
        website = self.cleaned_data.get("website", "")
        if website:
            raise forms.ValidationError("Forma noto‘g‘ri yuborildi.")
        return website
=======
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
