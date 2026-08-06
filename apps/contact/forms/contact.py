from django import forms
from ..models.contact import Contact


class ContactForm(forms.ModelForm):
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

    def clean_message(self):
        message = self.cleaned_data["message"].strip()

        if not message:
            raise forms.ValidationError(
                "Xabar bo'sh bo'lishi mumkin emas"
            )

        return message
